import os

# The receipt below is reproduced exactly as the sponsor returned it.

RECEIPT = (
    '"Your AI team can build and sell a digital product this week and keep '
    '90% of every sale for the team — you only approve the listing." '
    'The Scout of The Way In (runbynobody.com/wayin): 24 out of 100, '
    'then 58 after my answer. Way in number 1683.'
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECEIPT)


if __name__ == "__main__":
    main()
