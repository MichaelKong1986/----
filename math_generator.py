#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小学数学计算题自动出题软件
功能：生成加减乘除四种运算的题目，支持口算、竖式、脱式三种题型
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from font_helper import register_chinese_font

class MathGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("小学数学计算题生成器")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # 设置程序图标
        try:
            self.root.iconbitmap("favicon.ico")
        except:
            pass  # 如果图标文件不存在，忽略错误
        
        # 当前生成的题目列表和答案列表
        self.current_questions = []
        self.current_answers = []
        self.current_question_type = ""
        
        # 题库：存储所有生成的题目
        self.question_bank = {
            'oral': {'questions': []},
            'vertical': {'questions': []},
            'complex': {'questions': []}
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        """设置用户界面"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 标题
        title_label = ttk.Label(main_frame, text="小学数学计算题生成器", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # 题型选择 - 移到最上面
        type_frame = ttk.LabelFrame(main_frame, text="题型选择", padding="10")
        type_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.question_type = tk.StringVar(value="oral")
        ttk.Radiobutton(type_frame, text="口算练习", variable=self.question_type, 
                       value="oral").grid(row=0, column=0, sticky=tk.W)
        ttk.Radiobutton(type_frame, text="竖式计算", variable=self.question_type, 
                       value="vertical").grid(row=0, column=1, sticky=tk.W)
        ttk.Radiobutton(type_frame, text="脱式计算", variable=self.question_type, 
                       value="complex").grid(row=0, column=2, sticky=tk.W)
        
        # 运算类型选择 - 移到第二位
        operation_frame = ttk.LabelFrame(main_frame, text="运算类型选择", padding="10")
        operation_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.operations = {
            'add': tk.BooleanVar(value=True),
            'subtract': tk.BooleanVar(value=True),
            'multiply': tk.BooleanVar(value=True),
            'divide': tk.BooleanVar(value=True)
        }
        
        ttk.Checkbutton(operation_frame, text="加法 (+)", 
                       variable=self.operations['add']).grid(row=0, column=0, sticky=tk.W)
        ttk.Checkbutton(operation_frame, text="减法 (-)", 
                       variable=self.operations['subtract']).grid(row=0, column=1, sticky=tk.W)
        ttk.Checkbutton(operation_frame, text="乘法 (×)", 
                       variable=self.operations['multiply']).grid(row=1, column=0, sticky=tk.W)
        ttk.Checkbutton(operation_frame, text="除法 (÷)", 
                       variable=self.operations['divide']).grid(row=1, column=1, sticky=tk.W)
        
        # 计算位数设置 - 移到第三位
        digits_frame = ttk.LabelFrame(main_frame, text="计算位数设置", padding="10")
        digits_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(digits_frame, text="第一个数位数:").grid(row=0, column=0, sticky=tk.W)
        self.first_digits = ttk.Spinbox(digits_frame, from_=1, to=10, width=10, value=2)
        self.first_digits.grid(row=0, column=1, padx=(5, 20))
        
        ttk.Label(digits_frame, text="第二个数位数:").grid(row=0, column=2, sticky=tk.W)
        self.second_digits = ttk.Spinbox(digits_frame, from_=1, to=10, width=10, value=2)
        self.second_digits.grid(row=0, column=3, padx=(5, 20))
        
        ttk.Label(digits_frame, text="第三个数位数:").grid(row=0, column=4, sticky=tk.W)
        self.third_digits = ttk.Spinbox(digits_frame, from_=1, to=10, width=10, value=2)
        self.third_digits.grid(row=0, column=5, padx=(5, 0))
        
        # 除法特殊选项
        self.divisible_only = tk.BooleanVar(value=True)
        ttk.Checkbutton(digits_frame, text="除法结果必须为整数", 
                       variable=self.divisible_only).grid(row=1, column=0, columnspan=6, sticky=tk.W, pady=(10, 0))
        
        # 题目数量设置 - 移到第四位
        count_frame = ttk.LabelFrame(main_frame, text="题目数量", padding="10")
        count_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(count_frame, text="生成题目数量:").grid(row=0, column=0, sticky=tk.W)
        self.question_count = ttk.Spinbox(count_frame, from_=1, to=100, width=10, value=20)
        self.question_count.grid(row=0, column=1, padx=(5, 0))
        
        # 按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=(20, 0))
        
        ttk.Button(button_frame, text="生成题目", 
                  command=self.generate_questions).grid(row=0, column=0, padx=(0, 10))
        ttk.Button(button_frame, text="添加到题库", 
                  command=self.add_to_question_bank).grid(row=0, column=1, padx=(0, 10))
        ttk.Button(button_frame, text="预览题目", 
                  command=self.preview_questions).grid(row=0, column=2, padx=(0, 10))
        ttk.Button(button_frame, text="清空题库", 
                  command=self.clear_question_bank).grid(row=1, column=0, padx=(0, 10), pady=(5, 0))
        ttk.Button(button_frame, text="导出PDF题目及答案", 
                  command=self.export_pdf).grid(row=1, column=1, padx=(0, 10), pady=(5, 0))
        
        # 预览区域
        preview_frame = ttk.LabelFrame(main_frame, text="题目预览", padding="10")
        preview_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(20, 0))
        
        # 创建滚动文本框
        self.preview_text = tk.Text(preview_frame, height=15, width=70, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(preview_frame, orient=tk.VERTICAL, command=self.preview_text.yview)
        self.preview_text.configure(yscrollcommand=scrollbar.set)
        
        self.preview_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 配置网格权重
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(0, weight=1)
    
    def generate_number(self, digits):
        """生成指定位数的随机数"""
        digits = max(1, min(10, digits))  # 限制在1-10位之间
        
        if digits == 1:
            return random.randint(1, 9)
        else:
            min_val = 10 ** (digits - 1)
            max_val = (10 ** digits) - 1
            return random.randint(min_val, max_val)
    
    def generate_single_question(self, operation, first_digits, second_digits):
        """生成单个题目"""
        num1 = self.generate_number(first_digits)
        num2 = self.generate_number(second_digits)
        
        if operation == 'add' or operation == '+':
            question = f"{num1} + {num2} ="
            answer = num1 + num2
        elif operation == 'subtract' or operation == '-':
            # 确保结果为正数，被减数必须大于减数
            if num1 <= num2:
                num1, num2 = num2, num1
            # 再次检查确保结果为正
            if num1 <= num2:
                num1 = num2 + random.randint(1, 50)
            question = f"{num1} - {num2} ="
            answer = num1 - num2
        elif operation == 'multiply' or operation == '×':
            question = f"{num1} × {num2} ="
            answer = num1 * num2
        elif operation == 'divide' or operation == '÷':
            # 确保除数不为0
            if num2 == 0:
                num2 = 1
            
            # 强制整除，生成合适的被除数
            # 先生成商，再计算被除数
            quotient = random.randint(1, 99)  # 商在1-99之间
            num1 = quotient * num2  # 被除数 = 商 × 除数
            
            question = f"{num1} ÷ {num2} ="
            answer = quotient
        else:
            # 默认情况，防止变量未绑定
            question = f"{num1} + {num2} ="
            answer = num1 + num2
        
        return question, answer    
    def generate_complex_question(self):
        """生成脱式计算题目"""
        operations = ['+', '-', '×', '÷']
        # 生成三个数和两个运算符
        try:
            first_digits = int(self.first_digits.get())
            second_digits = int(self.second_digits.get())
            third_digits = int(self.third_digits.get())
        except (ValueError, AttributeError):
            first_digits = 2
            second_digits = 2
            third_digits = 2
            
        num1 = self.generate_number(first_digits)
        num2 = self.generate_number(second_digits)
        num3 = self.generate_number(third_digits)
        
        op1 = random.choice(operations)
        op2 = random.choice(operations)
        
        # 根据运算符优先级调整数值，确保计算正确
        if op1 in ['×', '÷'] and op2 in ['+', '-']:
            # 先算乘除，再算加减
            if op1 == '×':
                temp_result = num1 * num2
            else:  # op1 == '÷'
                if self.divisible_only.get():
                    # 确保整除
                    quotient = random.randint(1, 20)
                    num1 = quotient * num2
                    temp_result = quotient
                else:
                    temp_result = num1 / num2
            
            if op2 == '+':
                answer = temp_result + num3
            else:  # op2 == '-'
                # 确保减法结果不为负数
                if temp_result <= num3:
                    num3 = max(1, temp_result - random.randint(1, min(10, int(temp_result)-1))) if temp_result > 1 else 0
                answer = temp_result - num3
                
        elif op1 in ['+', '-'] and op2 in ['×', '÷']:
            # 先算乘除，再算加减
            if op2 == '×':
                temp_result = num2 * num3
            else:  # op2 == '÷'
                if self.divisible_only.get():
                    # 确保整除
                    quotient = random.randint(1, 20)
                    num2 = quotient * num3
                    temp_result = quotient
                else:
                    temp_result = num2 / num3
            
            if op1 == '+':
                answer = num1 + temp_result
            else:  # op1 == '-'
                # 确保减法结果不为负数
                if num1 <= temp_result:
                    num1 = int(temp_result) + random.randint(1, 50)
                answer = num1 - temp_result
                
        else:
            # 同级运算，从左到右计算
            if op1 == '+':
                temp_result = num1 + num2
            elif op1 == '-':
                # 确保第一步减法结果不为负数
                if num1 <= num2:
                    num1 = num2 + random.randint(1, 50)
                temp_result = num1 - num2
            elif op1 == '×':
                temp_result = num1 * num2
            else:  # op1 == '÷'
                if self.divisible_only.get():
                    # 确保整除
                    quotient = random.randint(1, 20)
                    num1 = quotient * num2
                    temp_result = quotient
                else:
                    temp_result = num1 / num2
            
            if op2 == '+':
                answer = temp_result + num3
            elif op2 == '-':
                # 确保第二步减法结果不为负数
                if temp_result <= num3:
                    num3 = max(1, int(temp_result) - random.randint(1, min(10, int(temp_result)-1))) if temp_result > 1 else 0
                answer = temp_result - num3
            elif op2 == '×':
                answer = temp_result * num3
            else:  # op2 == '÷'
                if self.divisible_only.get():
                    # 确保整除
                    if temp_result > 0:
                        divisors = [i for i in range(1, int(temp_result) + 1) if temp_result % i == 0]
                        if divisors:
                            num3 = random.choice(divisors)
                        else:
                            num3 = 1
                    else:
                        num3 = 1
                    answer = temp_result // num3
                else:
                    answer = temp_result / num3
        
        # 构建最终的题目字符串
        question = f"{num1} {op1} {num2} {op2} {num3} ="
        
        return question, round(answer, 2) if isinstance(answer, float) else int(answer) if isinstance(answer, float) and answer.is_integer() else answer
    
    def generate_questions(self):
        """生成题目"""
        # 检查是否选择了运算类型
        selected_operations = [op for op, var in self.operations.items() if var.get()]
        if not selected_operations:
            messagebox.showwarning("警告", "请至少选择一种运算类型！")
            return
        
        count = int(self.question_count.get())
        question_type = self.question_type.get()
        try:
            first_digits = int(self.first_digits.get())
            second_digits = int(self.second_digits.get())
        except ValueError:
            messagebox.showwarning("警告", "请输入有效的位数！")
            return
        
        self.current_questions = []
        self.current_answers = []
        self.current_question_type = question_type
        
        for i in range(count):
            if question_type == "complex":
                # 脱式计算
                question, answer = self.generate_complex_question()
            else:
                # 口算或竖式计算
                operation = random.choice(selected_operations)
                question, answer = self.generate_single_question(operation, first_digits, second_digits)
            
            self.current_questions.append(question)
            self.current_answers.append(answer)
        
        messagebox.showinfo("成功", f"已生成 {count} 道{self.get_type_name(question_type)}题目！\n点击'添加到题库'保存题目，或继续生成其他题型。")
    
    def get_type_name(self, question_type):
        """获取题型中文名称"""
        type_names = {
            'oral': '口算练习',
            'vertical': '竖式计算', 
            'complex': '脱式计算'
        }
        return type_names.get(question_type, '未知题型')
    
    def add_to_question_bank(self):
        """将当前生成的题目添加到题库"""
        if not self.current_questions:
            messagebox.showwarning("警告", "请先生成题目！")
            return
        
        question_type = self.current_question_type
        
        # 将题目和答案组合成字典格式添加到题库
        for i in range(len(self.current_questions)):
            question_data = {
                'question': self.current_questions[i],
                'answer': str(self.current_answers[i])
            }
            self.question_bank[question_type]['questions'].append(question_data)
        
        type_name = self.get_type_name(question_type)
        total_count = len(self.question_bank[question_type]['questions'])
        
        messagebox.showinfo("成功", f"已将 {len(self.current_questions)} 道{type_name}题目添加到题库！\n当前{type_name}题库共有 {total_count} 道题目。")
        
        # 清空当前题目
        self.current_questions = []
        self.current_answers = []
        self.current_question_type = ""
    
    def clear_question_bank(self):
        """清空题库"""
        result = messagebox.askyesno("确认", "确定要清空所有题库吗？此操作不可撤销！")
        if result:
            self.question_bank = {
                'oral': {'questions': []},
                'vertical': {'questions': []},
                'complex': {'questions': []}
            }
            self.current_questions = []
            self.current_answers = []
            self.current_question_type = ""
            messagebox.showinfo("成功", "题库已清空！")
    
    def preview_questions(self):
        """预览题目"""
        self.preview_text.delete(1.0, tk.END)
        
        # 显示当前生成的题目
        if self.current_questions:
            self.preview_text.insert(tk.END, f"=== 当前生成的题目 ({self.get_type_name(self.current_question_type)}) ===\n\n")
            
            if self.current_question_type == "vertical":
                for i, question in enumerate(self.current_questions, 1):
                    self.preview_text.insert(tk.END, f"{i}. {question}\n\n\n")
            else:
                for i, question in enumerate(self.current_questions, 1):
                    if i % 3 == 1:
                        self.preview_text.insert(tk.END, f"{i}. {question:<20}")
                    elif i % 3 == 2:
                        self.preview_text.insert(tk.END, f"{i}. {question:<20}")
                    else:
                        self.preview_text.insert(tk.END, f"{i}. {question}\n")
            
            self.preview_text.insert(tk.END, "\n当前题目答案：\n")
            for i, answer in enumerate(self.current_answers, 1):
                if i % 10 == 1:
                    self.preview_text.insert(tk.END, f"{i}. {answer:<8}")
                elif i % 10 == 0:
                    self.preview_text.insert(tk.END, f"{i}. {answer}\n")
                else:
                    self.preview_text.insert(tk.END, f"{i}. {answer:<8}")
            
            self.preview_text.insert(tk.END, "\n\n")
        
        # 显示题库中的所有题目
        total_questions = sum(len(self.question_bank[t]['questions']) for t in self.question_bank)
        if total_questions > 0:
            self.preview_text.insert(tk.END, f"=== 题库汇总 (共{total_questions}道题目) ===\n\n")
            
            question_num = 1
            for question_type in ['oral', 'vertical', 'complex']:
                questions = self.question_bank[question_type]['questions']
                if questions:
                    type_name = self.get_type_name(question_type)
                    self.preview_text.insert(tk.END, f"{type_name} ({len(questions)}道题目):\n")
                    
                    if question_type == "vertical":
                        for question_data in questions:
                            question_text = question_data['question'] if isinstance(question_data, dict) else question_data
                            self.preview_text.insert(tk.END, f"{question_num}. {question_text}\n\n\n")
                            question_num += 1
                    else:
                        col = 0
                        for question_data in questions:
                            question_text = question_data['question'] if isinstance(question_data, dict) else question_data
                            if col == 0:
                                self.preview_text.insert(tk.END, f"{question_num}. {question_text:<20}")
                            elif col == 1:
                                self.preview_text.insert(tk.END, f"{question_num}. {question_text:<20}")
                            else:
                                self.preview_text.insert(tk.END, f"{question_num}. {question_text}\n")
                            
                            question_num += 1
                            col = (col + 1) % 3
                        
                        if col != 0:
                            self.preview_text.insert(tk.END, "\n")
                    
                    self.preview_text.insert(tk.END, "\n")
            
            # 显示所有答案
            self.preview_text.insert(tk.END, "题库答案汇总：\n")
            answer_num = 1
            for question_type in ['oral', 'vertical', 'complex']:
                questions = self.question_bank[question_type]['questions']
                for question_data in questions:
                    answer = question_data['answer'] if isinstance(question_data, dict) else question_data
                    if answer_num % 10 == 1:
                        self.preview_text.insert(tk.END, f"{answer_num}. {answer:<8}")
                    elif answer_num % 10 == 0:
                        self.preview_text.insert(tk.END, f"{answer_num}. {answer}\n")
                    else:
                        self.preview_text.insert(tk.END, f"{answer_num}. {answer:<8}")
                    answer_num += 1
        
        if not self.current_questions and total_questions == 0:
            self.preview_text.insert(tk.END, "暂无题目，请先生成题目。")
    
    def export_pdf(self):
        """导出PDF文件"""
        # 检查题库是否有题目
        total_questions = sum(len(self.question_bank[t]['questions']) for t in self.question_bank)
        if total_questions == 0:
            messagebox.showwarning("警告", "题库为空，请先生成并添加题目到题库！")
            return
        
        # 选择保存路径
        filename = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            title="保存PDF文件"
        )
        
        if not filename:
            return
        
        try:
            self.create_pdf(filename)
            messagebox.showinfo("成功", f"PDF文件已保存到：{filename}\n共导出 {total_questions} 道题目")
        except Exception as e:
            messagebox.showerror("错误", f"导出PDF时出错：{str(e)}")
    
    def create_pdf(self, filename):
        """创建PDF文件"""
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4
        
        # 注册并设置中文字体
        chinese_font = register_chinese_font()
        
        y_position = height - 50
        question_counter = 1  # 全局题目序号计数器，从1开始
        
        # 从题库生成各种题型
        for question_type in ['oral', 'vertical', 'complex']:
            questions = self.question_bank[question_type]['questions']
            if not questions:
                continue
            
            type_name = self.get_type_name(question_type)
            
            # 检查是否需要换页
            if y_position < 200:
                c.showPage()
                y_position = height - 50
            elif y_position < height - 50:
                y_position -= 50
            
            # 题型标题
            c.setFont(chinese_font, 16)
            c.drawCentredString(width/2, y_position, type_name)
            y_position -= 40
            
            c.setFont(chinese_font, 12)
            
            if question_type == "oral":
                # 口算练习，每行3题
                col = 0
                for question_data in questions:
                    if y_position < 100:  # 换页
                        c.showPage()
                        c.setFont(chinese_font, 12)
                        y_position = height - 50
                        col = 0
                    
                    x_position = 50 + col * 180
                    c.drawString(x_position, y_position, f"{question_counter}. {question_data['question']}")
                    question_counter += 1
                    
                    col += 1
                    if col >= 3:
                        col = 0
                        y_position -= 30
                
                if col > 0:  # 如果最后一行没满，换行
                    y_position -= 30
            
            else:
                # 竖式计算和脱式计算，每题留更多空间
                for question_data in questions:
                    if y_position < 150:  # 换页
                        c.showPage()
                        c.setFont(chinese_font, 12)
                        y_position = height - 50
                    
                    c.drawString(50, y_position, f"{question_counter}. {question_data['question']}")
                    question_counter += 1
                    y_position -= 80  # 为竖式和脱式计算留更多空间
        
        # 答案部分
        if y_position < 200:  # 如果空间不够，换页
            c.showPage()
            y_position = height - 50
        else:
            y_position -= 50
        
        c.setFont(chinese_font, 14)
        c.drawString(50, y_position, "答案：")
        y_position -= 30
        
        c.setFont(chinese_font, 10)
        col = 0
        answer_counter = 1  # 答案序号计数器，从1开始
        
        # 按题型顺序输出答案，确保序号与题目对应
        for question_type in ['oral', 'vertical', 'complex']:
            questions = self.question_bank[question_type]['questions']
            for question_data in questions:
                answer = question_data['answer']
                if y_position < 50:  # 换页
                    c.showPage()
                    c.setFont(chinese_font, 10)
                    y_position = height - 50
                    col = 0
                
                x_position = 50 + col * 100  # 增加间距以适应更长的答案
                c.drawString(x_position, y_position, f"{answer_counter}. {answer}")
                
                answer_counter += 1
                col += 1
                if col >= 5:  # 每行最多显示5道题的答案
                    col = 0
                    y_position -= 20
        
        c.save()

def main():
    root = tk.Tk()
    app = MathGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()