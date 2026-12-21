# Grandpa, on phone bills.
LINE = (
    "Grandpa looked at my phone bill and said, 'In my day we hung up on people "
    "for free, and somehow we still knew when dinner was.'"
)

def main():
    from pathlib import Path
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")

main()
