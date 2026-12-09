#!/usr/bin/env python3
"""Write the SOL 24h low prediction to a text file."""

import sys
from pathlib import Path

PREDICTION = "$52.47: breaks the $53.02 Dec 5 low as the $61.05 rejection fails and BTC dominance 65.2% drains alt bids."

DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv):
    assert PREDICTION.startswith("$") and "$52.47" in PREDICTION
    output = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_OUTPUT)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PREDICTION, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
