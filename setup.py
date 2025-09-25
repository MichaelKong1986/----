from setuptools import setup, find_packages
import os

# 读取README文件
def read_readme():
    try:
        with open("README.md", "r", encoding="utf-8") as f:
            return f.read()
    except:
        return "小学数学计算题生成器"

setup(
    name="math-generator",
    version="1.9.0",
    author="Math Generator Team",
    description="小学数学计算题生成器",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    py_modules=["math_generator", "font_helper", "read_pdf", "read_pdf_detailed"],
    install_requires=[
        "reportlab>=4.0.0",
        "PyPDF2>=3.0.0",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "math-generator=math_generator:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.ico", "*.md"],
    },
    data_files=[
        ("", ["favicon.ico", "README.md"]),
    ],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Education",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)