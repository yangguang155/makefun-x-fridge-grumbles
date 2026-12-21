"""make.fun entry: "What the Fridge Grumbles at 2 AM".

The fridge is still obeying one 'extra ice' press from July 14, made
for a single lemonade: 11,408 cubes later it is December, 2 AM, and
even the dog has given up and drinks warm water. Malicious compliance
plus a precise number, a fresh mechanism instead of the saturated
leftover-judging / door-light / diet-shaming fridge jokes. The draft
won the blind round 10/10 and this detail variant won the mutation
round 8/8, both against decoys.
"""

import os

ENTRY = (
    "You pressed 'extra ice' on July 14, for one lemonade. "
    "I have made 11,408 cubes since. It is December, 2 AM. "
    "The dog drinks warm water now."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 139, f"entry must be 1-139 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
