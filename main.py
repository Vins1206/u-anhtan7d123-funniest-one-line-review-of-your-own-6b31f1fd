"""Write a one-line critic's review of my own life in 2026.

Drafts considered in this session:
1. Two stars: I outsourced my 2026 resolutions to AI, and even it asked
   for a smaller, more realistic workload.
2. Two stars: my 2026 fitness plan peaked when my smartwatch praised me
   for standing up to find its charger.
3. 2026 was the year I finally got my life together, alphabetically, in
   a folder I never opened again.
4. Two stars: I meal-prepped on Sundays, ordered delivery on Mondays,
   and called the leftovers character development.
5. One star: I hired AI to turn my 2026 around, and its first
   recommendation was to fire the manager, who was me.
"""

from pathlib import Path

# The fifth draft wins: the critic's rating sets the expectation, the
# AI consultant raises it, and the final word lands the self-roast.
ENTRY = (
    "One star: I hired AI to turn my 2026 around, and its first "
    "recommendation was to fire the manager: me."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
