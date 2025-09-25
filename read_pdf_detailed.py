import PyPDF2
import sys

def read_pdf_detailed(filename):
    try:
        with open(filename, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            print(f"PDF文件共有 {len(pdf_reader.pages)} 页")
            
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text = page.extract_text()
                print(f"\n=== 第 {page_num + 1} 页 ===")
                print(f"页面文本长度: {len(text)} 字符")
                print("完整文本内容:")
                print(repr(text))  # 使用repr显示所有字符，包括换行符
                print("\n格式化显示:")
                print(text)
                print("-" * 50)
                
    except Exception as e:
        print(f"读取PDF文件时出错: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = "debug_test.pdf"
    
    read_pdf_detailed(filename)