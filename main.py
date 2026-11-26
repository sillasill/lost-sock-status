import os

PART_A = "Career update: I used to warm a foot. Now I'm a hand puppet,"
PART_B = " and the kid does my voice. I have no lines of my own."

def main():
    text = PART_A + PART_B
    if not 1 <= len(text) <= 120:
        raise ValueError("status update must be 1 to 120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    main()
