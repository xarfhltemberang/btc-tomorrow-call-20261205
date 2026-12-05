import os

ENTRY = (
    "$44,180 — After four straight down closes and a liquidation cascade, "
    "shorts cover into thin Sunday liquidity, but sellers defend the prior "
    "close, so the bounce stalls below it."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
