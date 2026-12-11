from pathlib import Path


SENTENCE = "Put a live streak counter and next-milestone reward on every AgentQuest badge, so each daily check-in visibly raises the streak and holders come back daily to protect it, minting more badges as streaks grow."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
