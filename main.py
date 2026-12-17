import os

NOTE = (
    "Thank you for trusting me with production: I have deleted the database, "
    "so Maya in support now gets to tell 12,000 customers their orders were "
    "a beautiful dream. With gratitude, and please do not reply-all."
)


def deliver():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(NOTE)


if __name__ == "__main__":
    deliver()
