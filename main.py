#!/usr/bin/env python3
"""
文本转大写工具
AI 生成的示例程序 - AI Program Hub
"""

import sys

def convert_to_uppercase(text):
    """将文本转换为大写"""
    return text.upper()

def main():
    if len(sys.argv) > 1:
        # 从命令行参数读取
        input_text = " ".join(sys.argv[1:])
        
        # 检查是否是文件输入
        if input_text.startswith("@"):
            filename = input_text[1:]
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    input_text = f.read()
            except FileNotFoundError:
                print(f"错误：文件 '{filename}' 不存在")
                sys.exit(1)
        
        result = convert_to_uppercase(input_text)
        print(result)
    else:
        # 交互模式
        print("文本转大写工具 (输入 'quit' 退出)")
        print("-" * 40)
        
        while True:
            try:
                user_input = input("输入：").strip()
                
                if user_input.lower() == 'quit':
                    print("再见！")
                    break
                
                if not user_input:
                    continue
                
                result = convert_to_uppercase(user_input)
                print(f"输出：{result}")
                print()
                
            except KeyboardInterrupt:
                print("\n再见！")
                break
            except EOFError:
                break

if __name__ == "__main__":
    main()
