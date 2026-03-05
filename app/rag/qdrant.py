
from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance
from app.rag.config import settings

def client():
    return QdrantClient(url=settings.qdrant_url)

async def ensure_collection():
    qc=client()
    try:
        qc.get_collection(settings.qdrant_collection)
    except:
        qc.create_collection(
            collection_name=settings.qdrant_collection,
            vectors_config=VectorParams(size=1536,distance=Distance.COSINE)
        )
