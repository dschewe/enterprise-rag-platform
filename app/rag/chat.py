
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from app.rag.qdrant import client
from app.rag.config import settings

router=APIRouter()

def search(query):
    qc=client()
    emb=OpenAIEmbeddings(api_key=settings.openai_api_key)
    vec=emb.embed_query(query)
    res=qc.search(collection_name=settings.qdrant_collection,query_vector=vec,limit=5)
    return "\n".join([r.payload["text"] for r in res])

def stream_chat(question):
    llm=ChatOpenAI(model="gpt-4o-mini",streaming=True,api_key=settings.openai_api_key)
    context=search(question)
    messages=[{"role":"user","content":f"Context:{context}\nQuestion:{question}"}]
    for chunk in llm.stream(messages):
        yield f"data:{chunk.content}\n\n"

@router.post("/chat")
async def chat(body:dict):
    q=body["message"]
    return StreamingResponse(stream_chat(q),media_type="text/event-stream")
