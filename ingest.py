from hashlib import sha256
from pathlib import Path

from qdrant_client import models

from chunker import chunk
from store import MODEL, client


COLLECTION_NAME = "docs"
CORPUS_DIR = Path("corpus")


def stable_id(source: str, chunk_index: int) -> int:
    raw = f"{source}:{chunk_index}".encode("utf-8")
    digest = sha256(raw).digest()

    return int.from_bytes(digest[:8], "big") & ((1 << 63) - 1)


def main() -> None:
    files = sorted(CORPUS_DIR.glob("*.md"))

    if not files:
        raise RuntimeError("No Markdown files found in corpus/")

    points: list[models.PointStruct] = []

    total_chunks = 0

    for path in files:
        text = path.read_text(encoding="utf-8")
        chunks = chunk(text)

        print(f"{path.name}: {len(chunks)} chunks")

        for chunk_index, chunk_text in enumerate(chunks):
            point = models.PointStruct(
                id=stable_id(path.name, chunk_index),
                vector=models.Document(
                    text=chunk_text,
                    model=MODEL,
                ),
                payload={
                    "text": chunk_text,
                    "source": path.name,
                    "chunk": chunk_index,
                    "title": path.stem.replace("_", " ").title(),
                },
            )

            points.append(point)
            total_chunks += 1

        if not client.collection_exists(COLLECTION_NAME):
            client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=models.VectorParams(
                    size=client.get_embedding_size(MODEL),
                    distance=models.Distance.COSINE,
                ),
            )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
    )

    print()
    print(f"Documents indexed: {len(files)}")
    print(f"Chunks indexed: {total_chunks}")
    print(
        "Collection count:",
        client.count(collection_name=COLLECTION_NAME).count,
    )

    client.close()


if __name__ == "__main__":
    main()