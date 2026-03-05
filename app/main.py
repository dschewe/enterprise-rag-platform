
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.rag.ingest import router as ingest_router
from app.rag.chat import router as chat_router
from app.rag.logging import setup_logging
from app.rag.qdrant import ensure_collection

setup_logging()

app = FastAPI(title="RAG Platform")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest_router, prefix="/api")
app.include_router(chat_router, prefix="/api")

app.mount("/", StaticFiles(directory="app/ui", html=True), name="ui")

@app.on_event("startup")
async def startup():
    await ensure_collection()

@app.get("/health")
async def health():
    return {"status": "ok"}
