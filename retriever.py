from qdrant_client import models

from store import MODEL, client


COLLECTION_NAME = "docs"


def retrieve(query: str, limit: int = 5):
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=models.Document(
            text=query,
            model=MODEL,
        ),
        limit=limit,
        with_payload=True,
    ).points

    return results