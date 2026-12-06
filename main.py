import os

ENTRY = "We are delaying the launch again because our final boss has filed an HR complaint against the QA team that keeps killing him."


def main():
    assert 1 <= len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
