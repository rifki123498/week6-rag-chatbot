from rag import answer
from store import client


def print_sources(hits: list) -> None:
    if not hits:
        print("No sources available.")
        return

    for index, hit in enumerate(hits, start=1):
        payload = hit.payload or {}

        print(
            f"[{index}] "
            f"{payload.get('source', 'Unknown')} "
            f"#{payload.get('chunk', 'Unknown')} "
            f"score={hit.score:.3f}"
        )

        text = payload.get("text", "")
        print(f"    {text[:200].replace(chr(10), ' ')}")
        print()


def main() -> None:
    print("PE Due Diligence RAG Assistant")
    print("Commands: /sources, /quit")
    print()

    last_hits: list = []

    try:
        while True:
            question = input("you> ").strip()

            if not question:
                continue

            if question.lower() == "/quit":
                break

            if question.lower() == "/sources":
                print_sources(last_hits)
                continue

            reply, last_hits = answer(question)

            print()
            print("bot>")
            print(reply)
            print()

    finally:
        client.close()


if __name__ == "__main__":
    main()