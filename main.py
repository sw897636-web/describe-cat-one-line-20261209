import os

LINE = "My 14-pound tabby steals only my left running shoe, drags it to the bathtub at 4:12 a.m., and sits guarding it like it owes him money."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
