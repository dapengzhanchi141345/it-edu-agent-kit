# 配色参考库 — 教育系统专用调色板

## 一、紫色系深度扩展（20+变体）

### 1.1 经典Tailwind紫（通用安全）
```css
--tw-purple-50:  #faf5ff;
--tw-purple-100: #f3e8ff;
--tw-purple-200: #e9d5ff;
--tw-purple-300: #d8b4fe;
--tw-purple-400: #c084fc;
--tw-purple-500: #a855f7;
--tw-purple-600: #9333ea;
--tw-purple-700: #7e22ce;
--tw-purple-800: #6b21a8;
--tw-purple-900: #581c87;
```

### 1.2 深邃紫（竞赛专供）
```css
--deep-purple-50:  #f3f0ff;
--deep-purple-100: #e0d6ff;
--deep-purple-200: #c4b0ff;
--deep-purple-300: #a385ff;
--deep-purple-400: #855ef7;
--deep-purple-500: #6d3bef;
--deep-purple-600: #5b2fd6;
--deep-purple-700: #4a25b8;
--deep-purple-800: #3a1d94;
--deep-purple-900: #2c1570;
```

### 1.3 紫丁香（柔和亲和学生）
```css
--lilac-50:  #fcf5ff;
--lilac-100: #f8e8ff;
--lilac-200: #f0d4ff;
--lilac-300: #e5b8ff;
--lilac-400: #d494ff;
--lilac-500: #c470ff;
--lilac-600: #b04df0;
--lilac-700: #9635d6;
--lilac-800: #7a28b0;
--lilac-900: #5f1f8a;
```

### 1.4 紫灰（专业学术风）
```css
--muted-purple-50:  #f8f7fc;
--muted-purple-100: #ebe9f5;
--muted-purple-200: #d5d1ea;
--muted-purple-300: #b8b1d9;
--muted-purple-400: #9a8fc7;
--muted-purple-500: #7d71b5;
--muted-purple-600: #6659a3;
--muted-purple-700: #52468c;
--muted-purple-800: #423773;
--muted-purple-900: #342b5a;
```

## 二、渐变系统深度扩展

### 2.1 双重渐变（双色）
```
紫→蓝:    #667eea → #764ba2
紫→粉:    #8b5cf6 → #d946ef
紫→靛蓝:  #6366f1 → #a855f7
紫→青:    #7c3aed → #06b6d4
紫→琥珀:  #9333ea → #f59e0b  ← 竞赛级高端感
```

### 2.2 三重渐变（三色）
```
紫→粉→橙:  #7c3aed → #ec4899 → #fb923c  ← 游戏化/激励
靛蓝→紫→粉: #4338ca → #7c3aed → #c084fc ← 科技柔和
深紫→紫→蓝: #4c1d95 → #7c3aed → #3b82f6 ← 深邃专业
紫→紫罗兰→品: #9333ea → #c084fc → #e879f9 ← 纯紫渐变层次
```

### 2.3 径向渐变
```css
--radial-purple: radial-gradient(circle at 30% 30%, rgba(139,92,246,0.1) 0%, rgba(99,102,241,0.05) 50%, transparent 70%);
--radial-card: radial-gradient(circle at 100% 0%, rgba(168,85,247,0.08) 0%, transparent 50%);
```

### 2.4 锥形渐变（高级）
```css
--conic-purple: conic-gradient(from 0deg at 50% 50%, #8b5cf6, #6366f1, #a855f7, #7c3aed, #8b5cf6);
```

## 三、主题色方案包（即用型）

### Theme 1: 紫韵星辰 ★（竞赛首选）
```css
/* 教育系统特等奖配色方案 */
--primary: #7c3aed;
--primary-light: #a78bfa;
--primary-dark: #5b21b6;
--gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
--accent: #f59e0b;
--bg-page: linear-gradient(135deg, #f8f6ff 0%, #f0efff 50%, #f5f3ff 100%);
--bg-card: #ffffff;
--text-primary: #1e1b4b;
--text-secondary: #4b5563;
```

### Theme 2: 紫蝶花舞（学生亲和）
```css
/* 初中生友好 — 柔和活泼 */
--primary: #a855f7;
--primary-light: #d8b4fe;
--primary-dark: #7e22ce;
--gradient: linear-gradient(135deg, #c084fc 0%, #e879f9 50%, #f472b6 100%);
--accent: #06b6d4;
--bg-page: #faf5ff;
--bg-card: #ffffff;
--text-primary: #374151;
--text-secondary: #6b7280;
```

### Theme 3: 科技紫蓝（IoT/数据类）
```css
/* 物联网/数据面板 — 科技感强 */
--primary: #6366f1;
--primary-light: #a5b4fc;
--primary-dark: #4338ca;
--gradient: linear-gradient(135deg, #4338ca 0%, #6366f1 50%, #06b6d4 100%);
--accent: #10b981;
--bg-page: #0f172a;
--bg-card: #1e293b;
--text-primary: #f1f5f9;
--text-secondary: #94a3b8;
```

### Theme 4: 晨曦紫露（清新教育）
```css
/* 清新明亮 — 适合练习/考试系统 */
--primary: #8b5cf6;
--primary-light: #c4b5fd;
--primary-dark: #6d28d9;
--gradient: linear-gradient(135deg, #a78bfa 0%, #8b5cf6 50%, #7c3aed 100%);
--accent: #f97316;
--bg-page: linear-gradient(135deg, #f0f9ff 0%, #faf5ff 50%, #fdf2f8 100%);
--bg-card: rgba(255,255,255,0.85);
--text-primary: #1f2937;
--text-secondary: #6b7280;
```

### Theme 5: 紫金殿堂（特等奖专供）
```css
/* 高端质感 — 冲击特等奖专用 */
--primary: #7c3aed;
--primary-light: #a78bfa;
--primary-dark: #4c1d95;
--gradient: linear-gradient(135deg, #7c3aed 0%, #a855f7 40%, #f59e0b 100%);
--accent: #f59e0b;
--gold: #fbbf24;
--bg-page: linear-gradient(135deg, #0f0a1a 0%, #1a0f2e 50%, #0f172a 100%);
--bg-card: #1e1430;
--text-primary: #f8fafc;
--text-secondary: #c4b5fd;
```

### Theme 6: 薄暮紫烟（深色模式经典）
```css
/* 深色模式 — 护眼且高级 */
--primary: #a78bfa;
--primary-light: #ddd6fe;
--primary-dark: #7c3aed;
--gradient: linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #4c1d95 100%);
--accent: #f472b6;
--bg-page: #0f0a1a;
--bg-card: #1a102e;
--bg-card-hover: #221640;
--text-primary: #f1f5f9;
--text-secondary: #a5b4fc;
```

## 四、UI组件色彩映射

### 4.1 按钮色彩
```
主要按钮(默认):  渐变 #667eea → #764ba2  / 纯色 var(--primary-500)
主要按钮(hover): 渐变加深 / var(--primary-600)
主要按钮(active): var(--primary-700)
次要按钮:        白色边框 var(--primary-300)
文字按钮:        var(--primary-500)
危险按钮:        #ef4444
成功按钮:        #22c55e
幽灵按钮:        透明+边框var(--primary-200)
```

### 4.2 导航色彩
```
顶部导航栏:      毛玻璃 rgba(255,255,255,0.8) + backdrop-filter
侧边导航栏:      渐变深色 bg-gradient-to-b from-[#1e1b4b] to-[#312e81]
导航激活项:      var(--primary-400) + 左发光边框
导航悬停项:      rgba(255,255,255,0.1) 半透明白
```

### 4.3 卡片色彩
```
默认卡片背景:    #ffffff
卡片边框:        1px solid rgba(139,92,246,0.1)
卡片阴影:        0 4px 20px rgba(139,92,246,0.08)
卡片hover阴影:   0 8px 30px rgba(139,92,246,0.15)
卡片标题:        var(--text-primary)
卡片内容:        var(--text-secondary)
卡片底部动作:    var(--primary-500)
```

### 4.4 表单色彩
```
输入框边框:      var(--border) / rgba(139,92,246,0.2)
输入框聚焦:      2px solid var(--primary-400) + 紫色光晕
输入框标签:      var(--text-secondary)
输入框错误:      border #ef4444 + bg #fef2f2
输入框成功:      border #22c55e + bg #f0fdf4
占位文字:        var(--text-muted) / #9ca3af
```

### 4.5 进度/状态色彩
```
进度条背景:      var(--bg-tertiary)
进度条填充:      var(--gradient-primary)
进度条完成:      #22c55e
勋章/徽章:       金色渐变 #f59e0b → #fbbf24
等级图标:        紫色渐变 var(--gradient-primary)
经验值条:        var(--gradient-primary)
```

## 五、色彩心理学在教育中的应用

### 颜色 → 学习效果映射
```
紫色:    理性 + 创造力 + 想象力 → 最适合编程/逻辑课程
蓝色:    专注 + 信任 + 冷静 → 考试/练习/评估场景
绿色:    平衡 + 成长 + 正确 → 进度/完成/正确反馈
橙色:    活力 + 热情 + 激励 → CTA按钮/奖励/成就
粉色:    温暖 + 友善 + 亲和 → 低年级/入门引导
金色:    成就 + 高端 + 奖励 → 徽章/排名/竞赛获奖
```

### 禁忌搭配（教育系统慎用）
```
红+绿:     色盲不友好（约8%男生为红绿色盲）
高饱和紫+黄: 视觉疲劳，易烦躁
纯黑背景+白字: 阅读疲劳，不适合长时间学习
互补色大面积: 视觉冲击过强，分散注意力
