#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
字体辅助模块
用于解决PDF中文显示问题
"""

import os
import platform
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def get_chinese_font():
    """获取系统中文字体"""
    system = platform.system()
    
    if system == "Windows":
        # Windows系统字体路径
        font_paths = [
            "C:/Windows/Fonts/simhei.ttf",  # 黑体
            "C:/Windows/Fonts/simsun.ttc",  # 宋体
            "C:/Windows/Fonts/msyh.ttc",    # 微软雅黑
            "C:/Windows/Fonts/simkai.ttf",  # 楷体
        ]
    elif system == "Darwin":  # macOS
        font_paths = [
            "/System/Library/Fonts/PingFang.ttc",
            "/System/Library/Fonts/STHeiti Light.ttc",
            "/System/Library/Fonts/Helvetica.ttc",
        ]
    else:  # Linux
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
    
    # 查找可用字体
    for font_path in font_paths:
        if os.path.exists(font_path):
            return font_path
    
    return None

def register_chinese_font():
    """注册中文字体到reportlab"""
    font_path = get_chinese_font()
    
    if font_path:
        try:
            # 注册字体
            pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
            return 'ChineseFont'
        except Exception as e:
            print(f"注册字体失败: {e}")
            return 'Helvetica'  # 回退到默认字体
    else:
        print("未找到中文字体，使用默认字体")
        return 'Helvetica'

if __name__ == "__main__":
    font_name = register_chinese_font()
    print(f"使用字体: {font_name}")