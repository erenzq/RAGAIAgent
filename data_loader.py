from openai import OpenAI
from llama_index.readers.file import PDFReader
from llama_index.core.node_parser import SentenceSplitter
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url="https://api.tokenfactory.nebius.com/v1/",
    api_key=os.environ.get("NEBIUS_API_KEY")
)
EMBED_MODEL = "Qwen/Qwen3-Embedding-8B"
EMBED_DIM = 4096
splitter = SentenceSplitter(chunk_size=1000, chunk_overlap=200)


def load_and_chunk_pdf(file_path:str):
    docs = PDFReader().load_data(file=file_path)
    texts = [doc.text for doc in docs if getattr(doc, "text", None)]
    chunks = []
    for text in texts:
        chunks.extend(splitter.split_text(text))
    return chunks

def embed_texts(texts: list[str]) -> list[list[float]]:
    response = client.embeddings.create(
        model=EMBED_MODEL,
        input=texts
    )
    return [embedding.embedding for embedding in response.data]

def get_chat_completion(prompt: str, context: str):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Use the following contexts to answer the question. If the context does not contain the answer, say you don't know."},
            {"role": "user", "content": f"Context: {context}\n\nQuestion: {prompt}"},
        ]
    )
    return response.choices[0].message.content
