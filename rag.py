import os

from anthropic import Anthropic
from dotenv import load_dotenv

from retriever import retrieve


load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL")


if not ANTHROPIC_API_KEY:
    raise RuntimeError("ANTHROPIC_API_KEY is missing from .env")

if not ANTHROPIC_MODEL:
    raise RuntimeError("ANTHROPIC_MODEL is missing from .env")


anthropic = Anthropic(api_key=ANTHROPIC_API_KEY)


SYSTEM_PROMPT = (
    "Answer ONLY from the numbered sources provided. "
    "Cite like [1] or [2][3] after each factual claim. "
    "If the sources do not contain the answer, reply exactly: "
    "\"I don't have that in the knowledge base.\" "
    "Never use outside knowledge. "
    "Do not invent facts, assumptions, or citations."
)


def build_context(hits: list) -> str:
    parts: list[str] = []

    for index, hit in enumerate(hits, start=1):
        payload = hit.payload or {}

        source = payload.get("source", "Unknown")
        chunk_index = payload.get("chunk", "Unknown")
        text = payload.get("text", "")

        parts.append(
            f"[{index}] ({source} #{chunk_index})\n{text}"
        )

    return "\n\n".join(parts)


def answer(
    question: str,
    limit: int = 5,
) -> tuple[str, list]:
    hits = retrieve(
        query=question,
        limit=limit,
    )

    context = build_context(hits)

    user_prompt = (
        f"Sources:\n\n{context}\n\n"
        f"Question:\n{question}"
    )

    response = anthropic.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=700,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": user_prompt,
            }
        ],
    )

    reply = "".join(
        block.text
        for block in response.content
        if getattr(block, "type", None) == "text"
    )

    return reply.strip(), hits