import os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
OUT = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.png")

def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    data = open(SRC, "rb").read()
    assert data[:2] == b"\xff\xd8" and len(data) <= 1048576
    with open(OUT, "wb") as f:
        f.write(data)

if __name__ == "__main__":
    main()
