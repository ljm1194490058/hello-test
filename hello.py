#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的问候程序
输入名字，输出问候语和当前时间
"""

from datetime import datetime

def main():
    name = input("请输入你的名字: ")
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n你好，{name}！")
    print(f"当前时间: {current_time}\n")

if __name__ == "__main__":
    main()
