# CSS特效实现参考 — 教育系统UI效果配方

## 一、毛玻璃效果（Frosted Glass）

### 1.1 标准毛玻璃导航
```css
.glass-nav {
  background: rgba(255, 255, 255, 0.72);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(139, 92, 246, 0.1);
}
```

### 1.2 毛玻璃卡片
```css
.glass-card {
  background: linear-gradient(
    135deg,
    rgba(255, 255, 255, 0.9) 0%,
    rgba(255, 255, 255, 0.6) 100%
  );
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(139, 92, 246, 0.1);
}
```

### 1.3 深色毛玻璃
```css
.glass-dark {
  background: rgba(30, 27, 75, 0.6);
  backdrop-filter: blur(20px) saturate(150%);
  -webkit-backdrop-filter: blur(20px) saturate(150%);
  border: 1px solid rgba(139, 92, 246, 0.2);
}
```

## 二、卡片设计系统

### 2.1 标准卡片
```css
.card {
  background: #ffffff;
  border-radius: 16px;
  padding: 24px;
  border: 1px solid rgba(139, 92, 246, 0.08);
  box-shadow: 
    0 1px 3px rgba(139, 92, 246, 0.06),
    0 4px 12px rgba(139, 92, 246, 0.04);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}
.card:hover {
  transform: translateY(-2px);
  border-color: rgba(139, 92, 246, 0.2);
  box-shadow: 
    0 4px 12px rgba(139, 92, 246, 0.1),
    0 12px 32px rgba(139, 92, 246, 0.08);
}
```

### 2.2 渐变边框卡片（高级）
```css
.gradient-border-card {
  position: relative;
  background: #ffffff;
  border-radius: 16px;
  padding: 24px;
}
.gradient-border-card::before {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: 16px;
  padding: 1.5px;
  background: linear-gradient(135deg, #667eea, #764ba2, #a855f7);
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  pointer-events: none;
}
```

## 三、按钮设计系统

### 3.1 渐变主按钮
```css
.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #ffffff;
  border: none;
  border-radius: 10px;
  padding: 10px 24px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}
.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}
.btn-primary:active {
  transform: translateY(0);
  box-shadow: 0 2px 10px rgba(102, 126, 234, 0.2);
}
```

### 3.2 发光按钮（竞赛级）
```css
.btn-glow {
  background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
  color: white;
  border: none;
  border-radius: 12px;
  padding: 12px 28px;
  font-weight: 600;
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
}
.btn-glow::after {
  content: '';
  position: absolute;
  inset: -4px;
  border-radius: 16px;
  background: linear-gradient(135deg, #667eea, #a855f7, #c084fc);
  z-index: -1;
  filter: blur(12px);
  opacity: 0;
  transition: opacity 0.3s ease;
}
.btn-glow:hover::after {
  opacity: 0.6;
}
```

## 四、进度条与数据可视化

### 4.1 渐变进度条
```css
.progress-bar {
  height: 8px;
  background: #f3f4f6;
  border-radius: 999px;
  overflow: hidden;
}
.progress-bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #667eea, #764ba2);
  border-radius: 999px;
  transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
}
/* 动画进度条 */
.progress-bar-animated {
  background: linear-gradient(90deg, #667eea, #764ba2, #a855f7, #667eea);
  background-size: 200% 100%;
  animation: shimmer 2s linear infinite;
}
@keyframes shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
```

### 4.2 经验值条（游戏化）
```css
.xp-bar {
  background: linear-gradient(90deg, #7c3aed 0%, #a855f7 50%, #f59e0b 100%);
  border-radius: 999px;
  position: relative;
  overflow: hidden;
}
.xp-bar::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
  animation: xp-shine 2s ease-in-out infinite;
}
@keyframes xp-shine {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(100%); }
}
```

## 五、背景与纹理效果

### 5.1 紫色网格背景
```css
.bg-grid {
  background-image: 
    linear-gradient(rgba(139,92,246,0.05) 1px, transparent 1px),
    linear-gradient(90deg, rgba(139,92,246,0.05) 1px, transparent 1px);
  background-size: 40px 40px;
}
```

### 5.2 浮动光晕效果
```css
.bg-glow {
  position: relative;
  overflow: hidden;
}
.bg-glow::before {
  content: '';
  position: absolute;
  top: -20%;
  right: -10%;
  width: 400px;
  height: 400px;
  background: radial-gradient(circle, rgba(139,92,246,0.12) 0%, transparent 70%);
  pointer-events: none;
  animation: glow-float 8s ease-in-out infinite;
}
.bg-glow::after {
  content: '';
  position: absolute;
  bottom: -10%;
  left: -5%;
  width: 300px;
  height: 300px;
  background: radial-gradient(circle, rgba(99,102,241,0.08) 0%, transparent 70%);
  pointer-events: none;
  animation: glow-float 10s ease-in-out infinite reverse;
}
@keyframes glow-float {
  0%, 100% { transform: translate(0, 0); }
  33% { transform: translate(30px, -30px); }
  66% { transform: translate(-20px, 20px); }
}
```

## 六、徽章与成就系统

### 6.1 金色徽章
```css
.badge-gold {
  background: linear-gradient(135deg, #f59e0b 0%, #fbbf24 50%, #f59e0b 100%);
  color: #78350f;
  border-radius: 999px;
  padding: 4px 12px;
  font-size: 12px;
  font-weight: 700;
  box-shadow: 0 2px 8px rgba(245, 158, 11, 0.3);
}
```

### 6.2 发光等级图标
```css
.level-badge {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea, #764ba2);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: 800;
  font-size: 18px;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
  position: relative;
}
.level-badge::after {
  content: '';
  position: absolute;
  inset: -3px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea, #a855f7, #c084fc);
  z-index: -1;
  filter: blur(6px);
  opacity: 0.5;
}
```

## 七、过渡与动画

### 7.1 页面入场动画
```css
.page-enter {
  animation: fade-scale-in 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}
@keyframes fade-scale-in {
  from {
    opacity: 0;
    transform: scale(0.95) translateY(10px);
  }
  to {
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}
```

### 7.2 卡片入场动画（交错）
```css
.card-enter {
  opacity: 0;
  transform: translateY(20px);
  animation: card-slide-in 0.5s ease forwards;
}
.card-enter:nth-child(1) { animation-delay: 0.05s; }
.card-enter:nth-child(2) { animation-delay: 0.1s; }
.card-enter:nth-child(3) { animation-delay: 0.15s; }
.card-enter:nth-child(4) { animation-delay: 0.2s; }
.card-enter:nth-child(5) { animation-delay: 0.25s; }
.card-enter:nth-child(6) { animation-delay: 0.3s; }

@keyframes card-slide-in {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

## 八、响应式设计断点色彩

```css
/* 响应式设计色彩调整 */
/* 移动端可适当增加饱和度与对比度以补偿环境光干扰 */
@media (max-width: 768px) {
  :root {
    --primary-500: #7c3aed;   /* 略加深 */
    --text-primary: #111827;  /* 更深的文字 */
    --text-secondary: #374151;
    --bg-card: #ffffff;
    --shadow-card: 0 2px 12px rgba(0,0,0,0.08);
  }
}
```

## 九、打印样式色彩调整
```css
@media print {
  * {
    background: transparent !important;
    color: #000 !important;
    box-shadow: none !important;
    text-shadow: none !important;
  }
}
```

## 十、竞赛级配色组合速查

```
特等奖快速配色:
  主色: #7c3aed (紫色)
  渐变: #667eea → #764ba2 (紫蓝渐变)
  金色点缀: #f59e0b
  背景: #f8f6ff → #f0efff
  卡片: #ffffff + 紫影shadow

一等奖配色:
  主色: #8b5cf6 (紫罗兰)
  渐变: #8b5cf6 → #a855f7
  点缀: #06b6d4 (青色)
  背景: #f5f3ff

二等奖配色:
  主色: #a855f7 (粉紫)
  渐变: #c084fc → #e879f9
  点缀: #f472b6 (粉红)
  背景: #faf5ff
```
