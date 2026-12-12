import os

JOKE = (
    "My fridge started a group chat with the oven and microwave, and they "
    "voted 3-0 to lock me out after midnight; the toaster abstained, terrified."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
