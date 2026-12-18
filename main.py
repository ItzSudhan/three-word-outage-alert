"""Write a three-word production outage alert to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "Sev1 During Vows (on-call is the groom, rolling back before 'I do')"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert len(ENTRY.split(" (")[0].split()) == 3
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
