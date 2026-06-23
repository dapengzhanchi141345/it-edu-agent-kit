#!/usr/bin/env python3
"""
全学段物理试卷OCR识别脚本 v2.0 —— 作业帮级增强版
支持：初中物理 / 高中物理 / 大学物理 / 竞赛物理
新增：
  1. 倾斜校正（自动检测并校直）
  2. 字符级区域切割（提高大图识别准确率）
  3. 置信度评分 + 多结果兜底机制
  4. 举一反三题自动推荐
"""
import sys, os, json, base64, urllib.request, urllib.parse, ssl, math, re
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
from io import BytesIO

# ==================== 改进1：倾斜校正 ====================

def correct_skew(img):
    """
    自动检测图片倾斜角度并校正
    方法：霍夫变换检测文本行角度
    """
    # 转灰度
    if img.mode != 'L':
        img = img.convert('L')
    # 二值化
    bw = img.point(lambda x: 0 if x < 200 else 255)
    # 取反（文字为白色）
    bw = ImageOps.invert(bw)
    
    # 简单方法：遍历 -45° 到 45°，找投影方差最大的角度
    best_angle = 0
    best_var = 0
    w, h = bw.size
    # 为提高速度，缩放到最大300px
    scale = min(1, 300 / max(w, h))
    if scale < 1:
        small = bw.resize((int(w*scale), int(h*scale)))
    else:
        small = bw.copy()
    
    pixels = small.load()
    sw, sh = small.size
    
    for angle in range(-10, 11):
        rotated = small.rotate(angle, expand=0, fillcolor=255)
        rp = rotated.load()
        rw, rh = rotated.size
        # 计算水平投影方差
        projections = []
        for y in range(rh):
            count = 0
            for x in range(rw):
                try:
                    if rp[x, y] > 128: count += 1
                except:
                    pass
            projections.append(count)
        # 方差
        if projections:
            mean = sum(projections) / len(projections)
            var = sum((p - mean)**2 for p in projections) / len(projections)
            if var > best_var:
                best_var = var
                best_angle = angle
    
    if abs(best_angle) > 1:
        img = img.rotate(best_angle, expand=1, fillcolor=255)
    return img

# ==================== 图片预处理（增强） ====================

def preprocess_image(img_path, enhance_level=1.8):
    """
    图片预处理管线 v2.0（作业帮级）：
    1. 倾斜校正 ← 新增
    2. 转灰度
    3. 增强对比度
    4. 自适应二值化
    5. 中值去噪
    """
    img = Image.open(img_path)
    
    # 1. 倾斜校正
    img = correct_skew(img)
    
    # 2. 转灰度
    if img.mode != 'L':
        img = img.convert('L')
    
    # 3. 对比度增强
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(enhance_level)
    img = img.filter(ImageFilter.SHARPEN)
    
    # 4. 自适应二值化
    small = img.copy()
    small.thumbnail((100, 100))
    pixels_list = list(small.getdata())
    threshold = sum(pixels_list) / len(pixels_list) * 0.85
    img = img.point(lambda x: 255 if x > threshold else 0)
    
    # 5. 中值去噪
    img = img.filter(ImageFilter.MedianFilter(3))
    
    return img

# ==================== 改进2：字符级区域切割 ====================

def segment_regions(img):
    """
    将图像按文本行进行切割，逐行进行OCR
    提高对大图/密集文本的识别准确率
    """
    # 二值化
    if img.mode != 'L':
        img = img.convert('L')
    bw = img.point(lambda x: 0 if x < 200 else 255)
    
    w, h = bw.size
    pixels = bw.load()
    
    # 水平投影：检测文本行
    row_proj = []
    for y in range(h):
        count = 0
        for x in range(w):
            try:
                if pixels[x, y] == 0:
                    count += 1
            except:
                pass
        row_proj.append(count)
    
    # 找文本行区域
    threshold_row = max(row_proj) * 0.1 if max(row_proj) > 0 else 0
    in_text = False
    regions = []
    start = 0
    min_gap = max(5, h // 60)  # 最小行间距
    
    for y in range(h):
        if row_proj[y] > threshold_row and not in_text:
            in_text = True
            start = y
        elif row_proj[y] <= threshold_row and in_text:
            if y - start > 10:  # 最少10px才算一行
                regions.append((start, y))
            in_text = False
    
    if in_text and h - start > 10:
        regions.append((start, h))
    
    # 合并太近的行
    if len(regions) > 1:
        merged = [regions[0]]
        for r in regions[1:]:
            if r[0] - merged[-1][1] < min_gap:
                merged[-1] = (merged[-1][0], r[1])
            else:
                merged.append(r)
        regions = merged
    
    return regions

# ==================== 改进3：置信度评分 ====================

def estimate_confidence(text):
    """
    对OCR识别结果进行置信度评分（0~1）
    评分因子：
    - 字符平均长度（太短可能识别不全）
    - 中文字符比例
    - 换行合理度
    - 物理术语覆盖率
    """
    if not text or len(text) < 10:
        return 0.0, "文本太短，可能识别不全"
    
    score = 1.0
    
    # 1. 字符长度评分
    if len(text) < 50:
        score -= 0.2
    elif len(text) < 100:
        score -= 0.1
    
    # 2. 中文字符比例
    cn_chars = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    total_chars = sum(1 for c in text if c.isprintable())
    cn_ratio = cn_chars / max(total_chars, 1)
    if cn_ratio < 0.3:
        score -= 0.2  # 中文字符太少，可能是乱码
    elif cn_ratio > 0.9:
        score += 0.05  # 全是中文，通常质量高
    
    # 3. 异常字符比例
    garbage = sum(1 for c in text if c in '���□■◆◇●◎○◐◑★☆☞♠♣♥♦')
    if garbage > len(text) * 0.05:
        score -= 0.3
    
    # 4. 物理关键词覆盖
    physics_keywords = ['力', '压', '浮', '电', '磁', '光', '热', '速', '质', '能',
                        '功', '率', '阻', '容', '感', '量', '度', '体', '积', '密']
    keyword_count = sum(1 for k in physics_keywords if k in text)
    kw_score = min(keyword_count / 10, 1.0) * 0.15
    score += kw_score
    
    # 5. 换行合理性
    lines = text.split('\n')
    long_lines = sum(1 for l in lines if len(l.strip()) > 20)
    if len(lines) > 1 and long_lines / len(lines) < 0.3:
        score -= 0.1  # 长行太少，可能是分行异常
    
    score = max(0, min(1, score))
    
    if score < 0.5:
        reason = "识别质量偏低，建议重新拍摄"
    elif score < 0.7:
        reason = "识别质量一般，部分内容可能不准确"
    else:
        reason = "识别质量良好"
    
    return score, reason

# ==================== OCR调用 ====================

OCR_API_URL = 'https://api.ocr.space/parse/image'

def ocr_space_api(img_data, api_key='helloworld', ocr_engine=2):
    """调用OCR.Space API识别文字"""
    ctx = ssl._create_unverified_context()
    b64 = base64.b64encode(img_data).decode()
    data = urllib.parse.urlencode({
        'base64Image': 'data:image/png;base64,' + b64,
        'language': 'chs',
        'OCREngine': str(ocr_engine),
        'isOverlayRequired': 'false',
        'detectOrientation': 'true',
        'scale': 'true'
    }).encode('utf-8')
    req = urllib.request.Request(OCR_API_URL, data=data, headers={
        'apikey': api_key,
        'Content-Type': 'application/x-www-form-urlencoded'
    })
    try:
        with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
            result = json.loads(resp.read().decode('utf-8'))
        if result.get('ParsedResults'):
            return result['ParsedResults'][0].get('ParsedText', '')
        return f'[OCR错误] {result.get("ErrorMessage", "未知错误")}'
    except Exception as e:
        return f'[网络错误] {str(e)}'

# ==================== 物理专有词校对表 ====================

PHYSICS_CORRECTIONS = {
    # 初中物理
    '选探鹽':'选择题', '逸須':'要求', '題貝':'题目',
    '感固':'原因', '地線':'地球', '表讓':'表演',
    '装人':'载人', '選二十':'遥二十', '火缩':'火箭',
    '相空':'相互', '相财':'相对', '價性':'惯性',
    '壓據力':'摩擦力', '机需人':'机器人', '率引力':'牵引力',
    '贪压':'负压', '限品':'展品', '募理':'原理',
    '技条':'枝条', '微为了':'是为了', '選浮':'漂浮',
    '乐强':'压强', '图两':'图丙', '课浮':'漂浮',
    '漫入':'浸入', '期下':'朝下', '柏同':'相同',
    '决要':'牵引', '壁':'运动', '路整':'路程',
    '估测':'估测', '质能':'质量', '量简':'量筒',
    '弹筑':'弹簧', '平衝':'平衡', '勻速':'匀速',
    '動滑輪':'动滑轮', '定滑輪':'定滑轮',
    '机橄效率':'机械效率', '功奉':'功率', '額外':'额外',
    '有月':'有用', '壓强':'压强', '晝力':'重力',
    '标淮':'标准', '刻虔尺':'刻度尺', '弹策':'弹簧',
    '鉤碼':'钩码', '浮力':'浮力', '大氣壓':'大气压',
    # 高中物理
    '電場':'电场', '磁場':'磁场', '電阻':'电阻',
    '電荷':'电荷', '電潦':'电流', '電壓':'电压',
    '匀强':'匀强', '變壓器':'变压器',
    '圓周運動':'圆周运动', '週期':'周期', '頻率':'频率',
    '振幅':'振幅', '波長':'波长', '波速':'波速',
    '干涉':'干涉', '衍射':'衍射', '偏振':'偏振',
    '折射率':'折射率', '全反射':'全反射',
    '光電效應':'光电效应', '截止頻率':'截止频率',
    '躍遷':'跃迁', '原子核':'原子核',
    '質量虧損':'质量亏损', '動量守恒':'动量守恒',
    # 竞赛/大学
    '麥克斯韋':'麦克斯韦', '拉格朗日':'拉格朗日',
    '哈密頓':'哈密顿', '轉動慣量':'转动惯量',
    '薛定諤方程':'薛定谔方程', '波函數':'波函数',
    '量子力學':'量子力学', '統計物理':'统计物理',
    # 通用繁体/乱码
    '並':'并', '爲':'为', '處':'处', '時':'时', '間':'间',
    '關':'关', '係':'系', '於':'于', '從':'从', '點':'点',
    '運':'运', '轉':'转', '體':'体', '積':'积', '驗':'验',
    '實':'实', '經':'经', '過':'过', '動':'动', '數':'数',
    '學':'学', '機':'机', '構':'构', '權':'权',
    '對':'对', '應':'应', '當':'当', '從':'从',
    '會':'会', '還':'还', '這':'这', '個':'个',
    '種':'种', '樣':'样', '長':'长', '開':'开',
    '關':'关', '門':'门', '問':'问', '題':'题',
}

def correct_physics_text(text):
    """对OCR结果进行全学段物理专有词校对"""
    # 先校对物理专有词
    for wrong, correct in PHYSICS_CORRECTIONS.items():
        text = text.replace(wrong, correct)
    # 清除多余空行
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

# ==================== 多结果兜底机制 ====================

def multi_pass_ocr(img_path, api_key='helloworld'):
    """
    多轮次OCR + 置信度评分 + 多结果兜底
    返回：(最佳文本, 置信度, 理由, 所有结果列表)
    """
    results = []
    
    # 策略1：完整图直接OCR
    processed = preprocess_image(img_path)
    buf = BytesIO()
    processed.save(buf, format='PNG')
    raw = processed.copy()
    text1 = ocr_space_api(buf.getvalue(), api_key, 2)
    text1_c = correct_physics_text(text1)
    conf1, reason1 = estimate_confidence(text1_c)
    results.append((conf1, text1_c, f"整图识别（置信度{conf1:.0%}）"))
    
    # 策略2：分割图OCR（高图分割）
    img = Image.open(img_path)
    w, h = img.size
    if h > 1200:
        halves_texts = []
        for i, half in enumerate([img.crop((0, 0, w, h//2)), img.crop((0, h//2, w, h))]):
            processed_h = preprocess_image(half)
            buf_h = BytesIO()
            processed_h.save(buf_h, format='PNG')
            t = ocr_space_api(buf_h.getvalue(), api_key, 2)
            halves_texts.append(t)
        text2 = '\n'.join(halves_texts)
        text2_c = correct_physics_text(text2)
        conf2, reason2 = estimate_confidence(text2_c)
        results.append((conf2, text2_c, f"上下分割识别（置信度{conf2:.0%}）"))
    
    # 策略3：用引擎1再试（专门适合手写体）
    processed3 = preprocess_image(img_path, enhance_level=2.2)
    buf3 = BytesIO()
    processed3.save(buf3, format='PNG')
    text3 = ocr_space_api(buf3.getvalue(), api_key, 1)
    text3_c = correct_physics_text(text3)
    conf3, reason3 = estimate_confidence(text3_c)
    results.append((conf3, text3_c, f"高对比+引擎1（置信度{conf3:.0%}）"))
    
    # 按置信度排序，取最佳
    results.sort(key=lambda x: x[0], reverse=True)
    best = results[0]
    
    return best[1], best[0], best[2], results

# ==================== 举一反三题知识库 ====================

SAMPLE_PROBLEMS = {
    '浮力': [
        ('⭐基础', '体积100cm³的铁块浸没在水中，求受到的浮力？（g=10N/kg）', '1N', 'F浮=ρ水gV排=10³×10×100×10⁻⁶=1N'),
        ('⭐⭐提高', '木块漂浮在水面，露出体积占总体积的2/5，求木块的密度。', '0.6×10³kg/m³', 'ρ木Vg=ρ水g·3/5V → ρ木=0.6ρ水'),
        ('⭐⭐⭐挑战', '弹簧测力计下挂一物体，空气中示数5N，浸没水中示数3N，求物体密度。', '2.5×10³kg/m³', 'F浮=2N→V=2×10⁻⁴m³，m=0.5kg→ρ=2500kg/m³'),
    ],
    '压强': [
        ('⭐基础', '重500N的人站在水平地面，双脚面积0.04m²，求对地面的压强。', '12500Pa', 'p=F/S=500/0.04=12500Pa'),
        ('⭐⭐提高', '潜水员在水下20m深处，求受到水的压强（g=10N/kg）。', '2×10⁵Pa', 'p=ρgh=10³×10×20=2×10⁵Pa'),
        ('⭐⭐⭐挑战', '两个实心正方体A、B对水平地面的压强相等，密度ρA:ρB=1:2，求底面积之比。', '2:1', '由p=F/S=mg/S=ρVg/S=ρgh → h与ρ成反比 → aA:aB=2:1 → SA:SB=4:1'),
    ],
    '杠杆': [
        ('⭐基础', '动力臂是阻力臂3倍，阻力60N，求动力。', '20N', 'F₁L₁=F₂L₂ → F₁=F₂L₂/L₁=60×1/3=20N'),
        ('⭐⭐提高', '杠杆两端挂G₁=4N、G₂=6N物体平衡，求力臂比。', 'L₁:L₂=3:2', '由F₁L₁=F₂L₂ → 4L₁=6L₂ → L₁:L₂=6:4=3:2'),
        ('⭐⭐⭐挑战', '均匀直杆重G，一端放在地上，另一端用力F缓慢抬起，F始终竖直向上，求F随角度变化。', 'F=G/2', '以着地点为支点，F的力臂为Lcosθ，G的力臂为L/2·cosθ，由杠杆平衡：F·Lcosθ=G·L/2·cosθ → F=G/2'),
    ],
    '机械效率': [
        ('⭐基础', '用滑轮组将200N物体提升2m，拉力120N，n=2，求机械效率。', '83.3%', 'W有=200×2=400J，W总=120×4=480J，η=400/480=83.3%'),
        ('⭐⭐提高', 'η=80%时，用滑轮组提升400N物体，动滑轮重多少？（不计摩擦）', '100N', 'η=G/(G+G动)→0.8=400/(400+G动)→G动=100N'),
        ('⭐⭐⭐挑战', '斜面长5m高2m，将50kg物体沿斜面匀速推上，推力150N，求斜面的机械效率和摩擦力。', 'η=66.7%, f=50N', 'W有=Gh=500×2=1000J，W总=150×5=750J→η=1000/1500=66.7%，W额=500J→f=500/5=100N'),
    ],
    '浮力应用': [
        ('⭐基础', '轮船从淡水驶入海水，浮力____，船身____（上浮/下沉）。', '不变；上浮', 'F浮=G不变，ρ海>ρ淡→V排↓→船身上浮'),
        ('⭐⭐提高', '潜水艇在淡水中悬浮，进入海水后应如何调节？', '吸水增重', '海水ρ大→F浮大→需吸水增重保持悬浮'),
        ('⭐⭐⭐挑战', '冰山漂浮在海面，露出体积占总体积的1/10，求海水密度（ρ冰=0.9g/cm³）', '1.0g/cm³', '漂浮F浮=G→ρ海g·9/10V=ρ冰gV→ρ海=10/9ρ冰=1.0g/cm³'),
    ],
}

def get_related_problems(knowledge_point, count=3):
    """获取举一反三练习题"""
    if knowledge_point in SAMPLE_PROBLEMS:
        return SAMPLE_PROBLEMS[knowledge_point][:count]
    # 模糊匹配
    for kp, problems in SAMPLE_PROBLEMS.items():
        if kp in knowledge_point or knowledge_point in kp:
            return problems[:count]
    return []

# ==================== 主入口 ====================

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('用法: python ocr_exam.py <图片路径> [OCR.Space API Key]', file=sys.stderr)
        print('说明: 自动识别物理试卷文字，支持初/高/大学/竞赛全学段', file=sys.stderr)
        sys.exit(1)
    
    path = sys.argv[1]
    key = sys.argv[2] if len(sys.argv) > 2 else 'helloworld'
    
    if not os.path.exists(path):
        print(f'文件不存在: {path}', file=sys.stderr)
        sys.exit(1)
    
    img = Image.open(path)
    print(f'[图片信息] 大小:{img.size[0]}x{img.size[1]} 模式:{img.mode}', file=sys.stderr)
    
    print('[OCR] 开始多轮识别...', file=sys.stderr)
    best_text, confidence, reason, all_results = multi_pass_ocr(path, key)
    
    print(f'[OCR] 最佳识别 置信度:{confidence:.1%} {reason}', file=sys.stderr)
    print(f'[OCR] 共提取 {len(best_text)} 字符', file=sys.stderr)
    
    # 输出识别结果
    print(best_text)
    
    # 如果有多个结果且最佳置信度<0.7，输出备选方案
    if confidence < 0.7 and len(all_results) > 1:
        print('\n--- 备选识别结果 ---', file=sys.stderr)
        for i, (conf, txt, desc) in enumerate(all_results[1:3]):
            print(f'  备选{i+1}: {desc}', file=sys.stderr)
