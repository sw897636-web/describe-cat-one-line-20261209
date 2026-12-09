import os

LINE = "My 14-pound tabby hunts only my left running shoe: drags it into the dry tub at 4 a.m., yowls the muffled kill-cry through the laces, and has never once touched the right one."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
