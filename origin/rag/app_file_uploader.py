import time
import streamlit as st
from knowledge_base import KnowledgeBaseService

# --- 导入处理文档的库 ---
from docx import Document
from io import BytesIO
import pandas as pd
import PyPDF2  # 用于读取 PDF

st.title("知识库更新服务")

# --- 1. 修改上传组件，添加 'pdf' ---
uploader_file = st.file_uploader(
    "请上传TXT、Word、Excel或PDF文件",
    type=['txt', 'docx', 'xlsx', 'xls', 'pdf'],
    accept_multiple_files=False,
)

if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploader_file is not None:
    file_name = uploader_file.name
    file_size = uploader_file.size / 1024  # KB

    st.subheader(f"文件名：{file_name}")
    st.write(f"大小：{file_size:.2f} KB")

    text = ""
    try:
        # --- 2. 根据文件后缀名判断如何提取文本 ---

        if file_name.endswith('.txt'):
            # TXT 文件
            text = uploader_file.getvalue().decode("utf-8")

        elif file_name.endswith('.docx'):
            # Word 文件
            bytes_data = uploader_file.getvalue()
            doc = Document(BytesIO(bytes_data))
            text = "\n".join([para.text for para in doc.paragraphs])

        elif file_name.endswith(('.xlsx', '.xls')):
            # Excel 文件
            df = pd.read_excel(uploader_file)
            # 转换为 Markdown 以保留表格结构
            text = df.to_markdown(index=False)

        elif file_name.endswith('.pdf'):
            # --- PDF 文件处理 ---
            # 读取二进制数据
            bytes_data = uploader_file.getvalue()
            # 使用 PyPDF2 读取
            pdf_reader = PyPDF2.PdfReader(BytesIO(bytes_data))
            pdf_text = ""

            # 遍历每一页
            for page in pdf_reader.pages:
                page_text = page.extract_text()
                if page_text:  # 防止空页面报错
                    pdf_text += page_text + "\n"

            text = pdf_text

        else:
            st.error("不支持的文件格式")

    except Exception as e:
        st.error(f"读取文件时出错：{e}")
        st.stop()

    # --- 上传到向量数据库 ---
    with st.spinner("载入知识库中。。。"):
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.write(result)