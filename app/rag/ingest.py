
import uuid
from fastapi import APIRouter,UploadFile,File
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from qdrant_client.http.models import PointStruct
from pypdf import PdfReader
from app.rag.qdrant import client
from app.rag.config import settings

router=APIRouter()

def parse_file(file_bytes,filename):
    if filename.endswith(".pdf"):
        reader=PdfReader(file_bytes)
        text="\n".join([p.extract_text() or "" for p in reader.pages])
        return text
    return file_bytes.decode("utf-8","ignore")

@router.post("/ingest")
async def ingest(file:UploadFile=File(...)):
    raw=await file.read()
    text=parse_file(raw,file.filename)
    splitter=RecursiveCharacterTextSplitter(chunk_size=900,chunk_overlap=150)
    chunks=splitter.split_text(text)

    emb=OpenAIEmbeddings(api_key=settings.openai_api_key)
    vectors=emb.embed_documents(chunks)

    qc=client()
    points=[]
    for chunk,vec in zip(chunks,vectors):
        points.append(PointStruct(
            id=str(uuid.uuid4()),
            vector=vec,
            payload={"text":chunk,"filename":file.filename}
        ))
    qc.upsert(collection_name=settings.qdrant_collection,points=points)
    return {"chunks":len(points)}
