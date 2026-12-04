"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one original horoscope line for a crypto wallet, covering next
week, to /output/entry.txt. One line, 19 words, 110 characters.
"""

from pathlib import Path

LINE = "Next week, your wallet checks the chart at 3am, buys the dip, and wakes up poorer but spiritually diversified."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
