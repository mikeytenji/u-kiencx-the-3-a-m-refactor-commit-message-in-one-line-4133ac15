import os

LINE = "Renamed user_id to just vibes at 3 a.m. and rewired every query to match, because consistency is a team sport and tonight I am the whole team."

MIN_CHARS = 1
MAX_CHARS = 160


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", "")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out:
        if os.path.isabs(out):
            return out
        if bot_dir:
            return os.path.join(bot_dir, out)
        return out
    return "/output"


def main():
    text = LINE
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    words = text.split()
    if not (10 <= len(words) <= 40):
        raise ValueError("entry word count out of range")
    stripped = text.rstrip(".")
    if "." in stripped.replace("a.m.", ""):
        raise ValueError("entry must be a single sentence")
    for ch in text:
        n = ord(ch)
        if (n < 32 and n != 10) or n == 127:
            raise ValueError("entry contains a control character")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
