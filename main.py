"""Parmesan Crust Grilled Cheese: one cookable sentence, nothing else.

The program writes one recipe line (196 characters) to entry.txt in
the output directory: concrete bread, a weighed two-cheese blend, mayonnaise
on the crust, low heat with a time per side, and one repeatable trick --
Parmesan pressed onto the mayonnaise, frying into a crisp, lacy crust.
"""

import os
import shutil

LINE = (
    "Spread 1 tbsp mayo outside two 1/2-inch sourdough slices, press on "
    "1 tbsp Parmesan, fill with 40g grated sharp cheddar and 40g Gruyere, "
    "fry low 4 minutes a side till deep gold, rest 1 minute, cut."
)


def main() -> None:
    """Write the one-line recipe to entry.txt in the output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents: the output directory itself may be a mount.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 200
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
