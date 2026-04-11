import pymupdf4llm
from langchain_text_splitters import RecursiveCharacterTextSplitter
PDF_PATH = "./AboutAnthropic.pdf"
md_text = pymupdf4llm.to_markdown(PDF_PATH)


splitter = RecursiveCharacterTextSplitter(
    chunk_size=256,      # トークン数ではなく文字数なので少し多めに
    chunk_overlap=50,    # 前後の文脈を引き継ぐ
    separators=["。", "、", "\n", " ", ""],  # 日本語向け区切り
)

chunks = splitter.split_text(md_text)


print(f"PDFから抽出されたテキストを{len(chunks)}チャンクに分割しました。")


for i in range(len(chunks)):
    print(f"チャンク {i+1}:\n{chunks[i]}\n{'-'*40}")



