from pylate import indexes, models, retrieve
import pymupdf4llm
from langchain_text_splitters import RecursiveCharacterTextSplitter

PDF_PATH = "./AboutAnthropic.pdf"
md_text = pymupdf4llm.to_markdown(PDF_PATH)


splitter = RecursiveCharacterTextSplitter(
    chunk_size=256,      # トークン数ではなく文字数なので少し多めに
    chunk_overlap=50,    # 前後の文脈を引き継ぐ
    separators=["。", "、", "\n", " ", ""],  # 日本語向け区切り
)

documents_chunks = splitter.split_text(md_text)


# 1. モデルのロード
model = models.ColBERT(
    model_name_or_path="./model_weights",
)
print("モデルがロードされました。")

# 2. インデックスの初期化
index = indexes.Voyager(
    index_folder="my_pylate-index",
    index_name="jacolbert-index",
    override=True,
)
# 4. ドキュメントの登録
documents_ids = [str(i) for i in range(len(documents_chunks))]

documents_embeddings = model.encode(
    documents_chunks,
    batch_size=32,
    is_query=False,
    show_progress_bar=True,
)

index.add_documents(
    documents_ids=documents_ids,
    documents_embeddings=documents_embeddings,
)
print("インデックスが初期化されました。")
# 3. リトリーバーのセットアップ
retriever = retrieve.ColBERT(index=index)

print("documents_chunks len ->", len(documents_chunks))

print ("ドキュメントがインデックスに登録されました。")
# 5. クエリで検索
queries = ["最近アンソロピックで注目されているAIモデルの名前とは何ですか？"]
#queries = ["Claudeアプリ利用のためのチームの最小人数は？"]
#"日本人で最近アンソロピックに入った人いる？"
queries_embeddings = model.encode(
    queries,
    batch_size=32,
    is_query=True,
    show_progress_bar=True,
)

results = retriever.retrieve(
    queries_embeddings=queries_embeddings,
    k=3
)[0]


print("resultsの長さ:", len(results))
print(results)



retriever_id = results[0]["id"]
print("検索結果1:", retriever_id)

print(documents_chunks[int(retriever_id)])

retriever_id = results[1]["id"]
print("検索結果2:", retriever_id)

print(documents_chunks[int(retriever_id)])
