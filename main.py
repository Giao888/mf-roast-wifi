"""Roast Your Wi-Fi, No Mercy — entry for make.fun.

One line, aimed at the home network and every betrayal it has
buffered: a connection so slow it pre-loads its own loading
screens. Running this program serves the roast into entry.txt in
the harness output folder.
"""

import os

ROAST = (
    "My Wi-Fi is so slow it buffers my thoughts \u2014 I asked "
    "it to load a page and it came back with a loading screen "
    "for the loading screen."
)

HARDEST = 180
SERVE_AS = "entry.txt"


def the_roast():
    """Return the roast once it clears the 180-character gate.

    No mercy, but there is a length limit: even a betrayal this
    deep has to fit on one line.
    """
    if not 1 <= len(ROAST) <= HARDEST:
        raise ValueError("roast must fit the 180-character gate")
    return ROAST


def serve(folder):
    """Write the roast to entry.txt inside folder, exactly as told."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, SERVE_AS)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(the_roast())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback
    # for running this file by hand.
    serve(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
