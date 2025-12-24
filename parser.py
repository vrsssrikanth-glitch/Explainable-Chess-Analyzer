"""
parser.py
---------
Responsible for extracting valid SAN moves from PGN or raw text.
"""

import re
from typing import List

MOVE_REGEX = re.compile(
    r'\b(O-O-O|O-O|[KQNBR]?[a-h]?[1-8]?x?[a-h][1-8](?:=[KQNBR])?[+#]?)\b'
)

def extract_san_moves(text: str) -> List[str]:
    """
    Extracts SAN moves from PGN or free-form move text.
    PGN headers, move numbers, and annotations are ignored.
    """
    if not text:
        return []

    lines = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("["):
            lines.append(line)

    cleaned = " ".join(lines)
    cleaned = re.sub(r"\d+\.(\.\.)?", " ", cleaned)
    cleaned = re.sub(r"\$\d+", " ", cleaned)

    return MOVE_REGEX.findall(cleaned)