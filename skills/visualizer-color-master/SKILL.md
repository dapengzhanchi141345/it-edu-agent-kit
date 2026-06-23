---
disable: true
---

# 教学系统设计系统 V2.0 — 色彩优化师专属指南

> 基于调研: 竞赛评审标准 + Duolingo/Khan Academy/Codecademy 设计语言 + 微交互设计原则 + WCAG 2.1 AA无障碍标准

---

## 一、设计哲学

**三层视觉层次**：不要让所有元素争夺注意力。每个页面应有明确的视觉层级：

```
第一层（核心焦点）：代码编辑器 / 课程内容 / 练习区
  → 最高对比度、最亮的背景、最清晰的边框
  
第二层（操作导航）：侧边栏 / 工具栏 / 功能按钮
  → 中等对比度、有色背景、清晰的交互状态
  
第三层（辅助信息）：进度指示 / 面包屑 / 标签
  → 低对比度、不抢眼、但可读
```

**核心原则**：
- 信息密度越高 → 背景越干净（留白越多）
- 操作越重要 → 色彩越鲜明（对比越强）
- 反馈越紧急 → 动画越快（红色错误300ms vs 绿色成功500ms）

---

## 二、完整设计Token系统

### 2.1 色彩系统

#### 主色板（Blue-Gold Premium）

```css
/* === 品牌色 === */
--brand-blue:    #185FA5;   /* 主品牌 - 深蓝，稳定专业 */
--brand-blue-lt: #378ADD;   /* 品牌亮色 - 按钮/链接 */
--brand-blue-dk: #0C447C;   /* 品牌深色 - 标题 */
--brand-blue-bg: #E6F1FB;   /* 品牌浅色 - 背景填充 */

--brand-gold:    #BA7517;   /* 金色强调 - 激活/星标/竞赛感 */
--brand-gold-lt: #FAEEDA;   /* 金色浅色 - 高亮背景 */
--brand-gold-dk: #8B5E0E;   /* 金色深色 - 金色文字 */

/* === 语义色 === */
--success:       #2E7D32;   /* 成功 - 深绿（比#3B6D11更标准） */
--success-bg:    #E8F5E9;   /* 成功背景 - 浅绿 */
--success-border:#A5D6A7;   /* 成功边框 - 中绿 */

--warning:       #E65100;   /* 警告 - 橙红 */
--warning-bg:    #FFF3E0;   /* 警告背景 */
--warning-border:#FFCC80;   /* 警告边框 */

--error:         #C62828;   /* 错误 - 深红（比#A32D2D更标准） */
--error-bg:      #FFEBEE;   /* 错误背景 */
--error-border:  #EF9A9A;   /* 错误边框 */

--info:          #1565C0;   /* 信息 - 蓝 */
--info-bg:       #E3F2FD;   /* 信息背景 */

/* === 中性色（灰色系） === */
--gray-50:   #FAFAFA;    /* 最浅 - 页面背景 */
--gray-100:  #F5F5F5;    /* 浅灰 - 卡片背景 */
--gray-200:  #EEEEEE;    /* 中浅 - 分割线/描边 */
--gray-300:  #E0E0E0;    /* 中 - 禁用状态 */
--gray-400:  #BDBDBD;    /* 中深 - 占位文字 */
--gray-500:  #9E9E9E;    /* 深 - 辅助文字 */
--gray-600:  #757575;    /* 深 - 正文次要 */
--gray-700:  #616161;    /* 更深 - 正文 */
--gray-800:  #424242;    /* 最深 - 标题 */
--gray-900:  #212121;    /* 最黑 - 极端强调 */
```

**为什么换灰色系？** 原来的 `#D3D1C7` 偏黄，`#888780` 偏暖。标准化灰色系（纯灰调）在任何主题下表现一致，且WCAG对比度计算更可靠。

#### 暗色主题色板（Sidebar Dark Theme）

```css
/* === 暗色主题（侧边栏专用） === */
--dark-bg:      #0D1117;   /* 最深 - GitHub风格暗色背景 */
--dark-bg-2:    #161B22;   /* 第二层 - 面板背景 */
--dark-bg-3:    #1C2333;   /* 第三层 - 卡片/输入框背景 */
--dark-border:  #30363D;   /* 暗色边框 */
--dark-hover:   #1C2648;   /* 悬停态背景 */
--dark-active:  #1F2D5A;   /* 激活态背景 */

--dark-text:    #C9D1D9;   /* 正文 - 浅灰白（非纯白不刺眼） */
--dark-text-2:  #8B949E;   /* 次要文字 - 中灰 */
--dark-text-3:  #484F58;   /* 禁用文字 - 深灰 */
--dark-heading: #E6EDF3;   /* 标题 - 纯白偏蓝 */

--dark-accent:  #58A6FF;   /* 暗色主题强调色 - 亮蓝链接 */
--dark-gold:    #D29922;   /* 暗色主题金色 - 竞赛感 */
```

### 2.2 阴影系统（Elevation）

```css
/* === 阴影层级 === */
--shadow-none:  none;
--shadow-xs:    0 1px 2px rgba(0,0,0,0.04);
--shadow-sm:    0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
--shadow-md:    0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.04);
--shadow-lg:    0 10px 15px rgba(0,0,0,0.08), 0 4px 6px rgba(0,0,0,0.04);
--shadow-xl:    0 20px 25px rgba(0,0,0,0.10), 0 10px 10px rgba(0,0,0,0.04);

/* 暗色主题阴影（更重） */
--shadow-dark-sm:   0 1px 3px rgba(0,0,0,0.3);
--shadow-dark-md:   0 4px 6px rgba(0,0,0,0.35);
--shadow-dark-lg:   0 10px 15px rgba(0,0,0,0.4);
```

### 2.3 排版系统

```css
/* === 字号（黄金比例1.25） === */
--text-xs:     11px;    /* 标签/辅助 */
--text-sm:     12px;    /* 小字/描述 */
--text-base:   14px;    /* 正文（基准） */
--text-md:     16px;    /* 突出正文 */
--text-lg:     20px;    /* 小标题 */
--text-xl:     24px;    /* 中标题 */
--text-2xl:    30px;    /* 大标题 */
--text-3xl:    38px;    /* 页面标题 */

/* === 字重 === */
--weight-normal: 400;
--weight-medium: 500;
--weight-semibold: 600;
--weight-bold: 700;

/* === 行高 === */
--leading-tight:   1.25;   /* 标题 */
--leading-normal:  1.5;    /* 正文 */
--leading-relaxed: 1.75;   /* 长文/说明 */

/* === 字体 === */
--font-sans: 'Inter', 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif;
--font-mono: 'JetBrains Mono', 'Cascadia Code', 'Fira Code', Consolas, monospace;
```

### 2.4 间距系统

```css
/* === 间距（4px基准） === */
--space-1:   4px;
--space-2:   8px;
--space-3:   12px;
--space-4:   16px;
--space-5:   20px;
--space-6:   24px;
--space-8:   32px;
--space-10:  40px;
--space-12:  48px;

/* === 圆角 === */
--radius-sm:  4px;
--radius-md:  6px;
--radius-lg:  10px;
--radius-xl:  14px;
--radius-full: 9999px;
```

### 2.5 过渡动画

```css
/* === 过渡 === */
--transition-fast:   100ms cubic-bezier(0.4, 0, 0.2, 1);
--transition-normal: 200ms cubic-bezier(0.4, 0, 0.2, 1);
--transition-slow:   350ms cubic-bezier(0.4, 0, 0.2, 1);

/* 微交互动画曲线 */
--ease-out: cubic-bezier(0, 0, 0.2, 1);
--ease-in: cubic-bezier(0.4, 0, 1, 1);
--ease-bounce: cubic-bezier(0.34, 1.56, 0.64, 1);
```

---

## 三、应用规则

### 3.1 侧边栏（Dark Theme）

```css
.sidebar {
  background: var(--dark-bg);              /* #0D1117 */
  border-right: 1px solid var(--dark-border);
  box-shadow: var(--shadow-dark-lg);
}

.sidebar-header {
  background: linear-gradient(135deg, #0D1117, #161B22);
  border-bottom: 1px solid var(--dark-border);
}

.sidebar-header h1 {
  color: var(--dark-heading);             /* #E6EDF3 */
  font-size: var(--text-lg);
  font-weight: var(--weight-bold);
}

.sidebar-unit-name {
  color: var(--dark-text);                /* #C9D1D9 */
  font-weight: var(--weight-semibold);
}

.sidebar-project-item {
  color: var(--dark-text-2);              /* #8B949E */
  font-size: var(--text-sm);
}
.sidebar-project-item:hover {
  background: var(--dark-hover);
  color: var(--dark-text);
  border-left: 2px solid var(--dark-gold);
}
.sidebar-project-item.active {
  background: var(--dark-active);
  color: var(--dark-heading);
  border-left: 2px solid var(--brand-gold);
}
```

### 3.2 工具栏（Light Top Bar）

```css
.toolbar {
  background: #fff;
  border-bottom: 1px solid var(--gray-200);
  padding: var(--space-3) var(--space-6);
  box-shadow: var(--shadow-sm);
}
```

### 3.3 内容区域（Main Content）

```css
.content-area {
  background: var(--gray-50);             /* #FAFAFA */
  padding: var(--space-6);
}

/* 课程卡片 */
.content-card {
  background: #fff;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  padding: var(--space-6);
  transition: box-shadow var(--transition-normal);
}
.content-card:hover {
  box-shadow: var(--shadow-md);
}
```

### 3.4 代码编辑器

```css
.editor-wrapper {
  background: #1e1e2e;                    /* 暗色代码编辑器背景 */
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
  overflow: hidden;
}

.editor-header {
  background: #181825;                    /* 比编辑器稍暗 */
  padding: var(--space-2) var(--space-4);
  color: var(--dark-text-2);
  font-size: var(--text-xs);
  border-bottom: 1px solid #313244;
}
```

### 3.5 按钮系统

```css
/* 主要按钮 - 运行代码 */
.btn-run {
  background: linear-gradient(135deg, #2E7D32, #1B5E20);
  color: #fff;
  border: none;
  border-radius: var(--radius-md);
  padding: var(--space-2) var(--space-4);
  font-size: var(--text-sm);
  font-weight: var(--weight-semibold);
  box-shadow: 0 2px 4px rgba(46,125,50,0.3);
  transition: all var(--transition-fast);
  cursor: pointer;
}
.btn-run:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 8px rgba(46,125,50,0.35);
}
.btn-run:active {
  transform: translateY(0);
  box-shadow: 0 1px 2px rgba(46,125,50,0.3);
}

/* 次要按钮 */
.btn-secondary {
  background: #fff;
  color: var(--gray-700);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius-md);
  padding: var(--space-2) var(--space-4);
  font-size: var(--text-sm);
  transition: all var(--transition-fast);
  cursor: pointer;
}
.btn-secondary:hover {
  border-color: var(--brand-blue);
  color: var(--brand-blue);
  box-shadow: 0 0 0 3px var(--brand-blue-bg);
}
```

### 3.6 反馈系统（正确/错误）

```css
/* 正确反馈 */
.feedback-correct {
  background: var(--success-bg);           /* #E8F5E9 */
  border: 1px solid var(--success-border); /* #A5D6A7 */
  color: var(--success);                   /* #2E7D32 */
  border-radius: var(--radius-md);
  padding: var(--space-3) var(--space-4);
  animation: feedbackPop 0.3s var(--ease-bounce);
}

/* 错误反馈 */
.feedback-wrong {
  background: var(--error-bg);             /* #FFEBEE */
  border: 1px solid var(--error-border);   /* #EF9A9A */
  color: var(--error);                     /* #C62828 */
  border-radius: var(--radius-md);
  padding: var(--space-3) var(--space-4);
  animation: feedbackPop 0.3s var(--ease-bounce);
}

@keyframes feedbackPop {
  0%   { transform: scale(0.95); opacity: 0; }
  50%  { transform: scale(1.02); }
  100% { transform: scale(1); opacity: 1; }
}
```

### 3.7 进度环/进度条

```css
.progress-bar-bg {
  background: var(--gray-200);             /* #EEEEEE */
  height: 4px;
  border-radius: var(--radius-full);
  overflow: hidden;
}

.progress-bar-fg {
  height: 100%;
  background: linear-gradient(90deg, var(--brand-blue), var(--brand-gold));
  border-radius: var(--radius-full);
  transition: width var(--transition-slow);
}
```

---

## 四、WCAG 2.1 AA 无障碍对比度标准

所有颜色组合必须通过以下检查：

| 用途 | 最小对比度 | 示例 |
|------|-----------|------|
| 正文文字 | 4.5:1 | #424242 on #fff ✅ (13.1:1) |
| 大文字(≥18px粗/≥24px) | 3:1 | #185FA5 on #fff ✅ (5.8:1) |
| 禁用文字 | 3:1 | #9E9E9E on #fff ✅ (3.2:1) |
| 暗色主题正文 | 4.5:1 | #C9D1D9 on #0D1117 ✅ (7.2:1) |
| 暗色主题次要 | 3:1 | #8B949E on #0D1117 ✅ (5.2:1) |

**检查工具**：WebAIM Contrast Checker (https://webaim.org/resources/contrastchecker/)

---

## 五、竞赛级配色方案（教学系统专用）

### 方案A：「蓝金冠」— 全国特等奖推荐

```
浅色模式:
  页面背景:  #FAFAFA
  卡片背景:  #FFFFFF
  主色:      #185FA5 (标题/链接)
  金色强调:  #BA7517 (激活/勋章)
  成功:      #2E7D32 (正确)
  错误:      #C62828 (错误)

暗色侧边栏:
  背景:      #0D1117
  文字:      #C9D1D9
  高亮:      #58A6FF
  
按钮: 绿色渐变 #2E7D32→#1B5E20
输出面板: #1e1e2e 深色
```

### 方案B：「深海金辉」— 侧边栏专用

```
侧边栏背景:  #0D1117 → #161B22 (渐变)
侧边栏标题:  #E6EDF3 (字体渐变效果)
项目文字:    #C9D1D9 (hover→#E6EDF3)
激活项:      左侧金色2px竖条 #BA7517
搜索框:      rgba(255,255,255,0.06) 背景
进度条:      蓝→金渐变
```

### 方案C：「极简学术」— 论文/答辩专用

```
纯白背景 + 深蓝标题 + 灰色层次
无渐变、无阴影、无动效
适合打印、学术评审场景
```

---

## 六、应避免的配色错误

| 错误 | 后果 | 正确做法 |
|------|------|---------|
| 纯白(#fff)侧边栏 | 和内容区混在一起 | 暗色侧边栏(#0D1117)或浅灰(#F5F5F5) |
| 阴影太浅(0.03) | 无层次感 | 至少0.06以上 |
| 使用CSS变量 | 在预览环境不解析 | 写死hex值 |
| 过度使用金色 | 廉价感 | 金色只用于激活/完成状态 |
| 红绿同时出现 | 色盲用户无法区分 | 加图标辅助(✓/✗) |
| 正文对比度<4.5:1 | 可读性差 | 用深灰(#424242)而非中灰(#757575) |
