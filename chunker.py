def tok_len(text: str) -> int:
    return max(1, len(text) // 4)


def chunk(
    text: str,
    max_tokens: int = 350,
    overlap: int = 50,
) -> list[str]:
    paragraphs = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    chunks: list[str] = []
    buffer = ""

    for paragraph in paragraphs:
        if (
            buffer
            and tok_len(buffer) + tok_len(paragraph) > max_tokens
        ):
            chunks.append(buffer.strip())

            overlap_chars = overlap * 4
            buffer = buffer[-overlap_chars:]

        if buffer:
            buffer += "\n\n"

        buffer += paragraph

    if buffer.strip():
        chunks.append(buffer.strip())

    return chunks