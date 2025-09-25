import PyPDF2
import sys

def read_pdf(file_path):
    """读取PDF文件内容"""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            print(f"PDF文件共有 {len(pdf_reader.pages)} 页")
            
            for page_num, page in enumerate(pdf_reader.pages):
                print(f"\n=== 第 {page_num + 1} 页 ===")
                page_text = page.extract_text()
                print(page_text)
                text += page_text + "\n"
            
            return text
    except Exception as e:
        print(f"读取PDF文件时出错: {e}")
        return None

if __name__ == "__main__":
    pdf_path = r"c:\Users\70R2117\Desktop\数学计算\计算.pdf"
    content = read_pdf(pdf_path)