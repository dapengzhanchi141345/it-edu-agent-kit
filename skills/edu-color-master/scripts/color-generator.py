#!/usr/bin/env python3
"""配色生成器 — 从主色自动生成完整CSS变量体系"""

import sys
import json
from colorsys import rgb_to_hls, hls_to_rgb, rgb_to_hsv, hsv_to_rgb

def hex_to_rgb(hex_color):
    """#RRGGBB → (r, g, b) 0-255"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(r, g, b):
    """(r, g, b) 0-255 → #RRGGBB"""
    return f'#{int(r):02x}{int(g):02x}{int(b):02x}'

def interpolate_color(c1, c2, t):
    """线性插值两个颜色"""
    r = c1[0] + (c2[0] - c1[0]) * t
    g = c1[1] + (c2[1] - c1[1]) * t
    b = c1[2] + (c2[2] - c1[2]) * t
    return (r, g, b)

def generate_color_scale(hex_color, steps=10):
    """
    从主色生成10阶色阶 (50-900)
    使用HSL模型：保持色相，调整明度和饱和度
    """
    r, g, b = hex_to_rgb(hex_color)
    h, l, s = rgb_to_hls(r / 255, g / 255, b / 255)
    
    colors = []
    for i in range(steps):
        # 第0步(i=0): 非常浅(lightness高, saturation低)
        # 第5步(i=5): 主色
        # 第9步(i=9): 非常深(lightness低, saturation略高)
        
        if i < 5:
            # 浅色端：线性增加lightness并降低saturation
            t = (5 - i) / 5
            new_l = min(1.0, l + t * (1 - l) * 0.85)
            new_s = max(0, s - t * s * 0.6)
        elif i == 5:
            new_l, new_s = l, s
        else:
            # 深色端：降低lightness并略增saturation
            t = (i - 5) / 4
            new_l = max(0, l - t * l * 0.7)
            new_s = min(1.0, s + t * (1 - s) * 0.3)
        
        nr, ng, nb = [int(c * 255) for c in hls_to_rgb(h, new_l, new_s)]
        colors.append(rgb_to_hex(nr, ng, nb))
    
    return colors

def generate_gradient(hex1, hex2, direction="135deg"):
    """生成线性渐变字符串"""
    return f"linear-gradient({direction}, {hex1} 0%, {hex2} 100%)"

def generate_triple_gradient(hex1, hex2, hex3, direction="135deg"):
    """生成三色渐变"""
    return f"linear-gradient({direction}, {hex1} 0%, {hex2} 50%, {hex3} 100%)"

def generate_complete_system(primary_hex, name="自定义"):
    """从主色生成完整的配色系统"""
    scale = generate_color_scale(primary_hex)
    r, g, b = hex_to_rgb(primary_hex)
    h, l, s = rgb_to_hls(r / 255, g / 255, b / 255)
    
    # 色相偏移生成辅助色
    h2 = (h + 0.15) % 1.0  # 偏移54°
    h3 = (h + 0.25) % 1.0  # 偏移90°
    
    sec_rgb = [int(c * 255) for c in hls_to_rgb(h2, l, s)]
    acc_rgb = [int(c * 255) for c in hls_to_rgb(h3, l, min(1.0, s * 1.2))]
    
    secondary = rgb_to_hex(*sec_rgb)
    accent = rgb_to_hex(*acc_rgb)
    
    print(f"\n{'='*60}")
    print(f"  配色系统生成 — {name}")
    print(f"  主色: {primary_hex}")
    print(f"{'='*60}")
    
    print(f"\n/* === 品牌色 {name} === */")
    levels = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]
    for i, level in enumerate(levels):
        print(f"--{name.lower().replace(' ', '-')}-{level}: {scale[i]};")
    
    print(f"\n/* === 渐变 === */")
    print(f"--gradient-primary: {generate_gradient(scale[4], scale[6])};")
    print(f"--gradient-secondary: {generate_gradient(secondary, scale[5])};")
    print(f"--gradient-accent: {generate_triple_gradient(scale[4], scale[5], accent)};")
    
    print(f"\n/* === 辅助色 === */")
    print(f"--secondary: {secondary};")
    print(f"--accent: {accent};")
    
    print(f"\n/* === 语义色（标准） === */")
    print("--success: #22c55e;")
    print("--warning: #f59e0b;")
    print("--error: #ef4444;")
    print("--info: #3b82f6;")

def list_presets():
    """列出所有预设配色"""
    presets = {
        "标准紫": "#8b5cf6",
        "深紫": "#7c3aed",
        "紫罗兰": "#a855f7",
        "靛蓝紫": "#6366f1",
        "紫丁香": "#c084fc",
        "宝石紫": "#9333ea",
        "紫红": "#d946ef",
        "皇室紫": "#6d28d9",
    }
    print("\n可用预设配色:")
    print("-" * 30)
    for name, hex_color in presets.items():
        scale = generate_color_scale(hex_color)
        # 创建简单的色阶预览
        preview = " ".join(["▓" for _ in scale])
        print(f"  {name:8s} {hex_color:10s} {scale[4]:10s} {preview}")
    return presets

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--list" or sys.argv[1] == "-l":
            list_presets()
        else:
            primary = sys.argv[1]
            name = sys.argv[2] if len(sys.argv) > 2 else "Custom"
            generate_complete_system(primary, name)
    else:
        list_presets()
        print("\n用法: python color-gen.py <hex_color> [名称]")
        print("示例: python color-gen.py #7c3aed 深紫")
