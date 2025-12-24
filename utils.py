"""
utils.py
--------
Shared helper utilities.
"""

def mover_from_ply(ply: int) -> str:
    """
    Determines mover color based on ply number.
    """
    return "White" if ply % 2 == 1 else "Black"


def format_cp(value: int) -> str:
    """
    Formats centipawn value for display.
    """
    if abs(value) >= 10000:
        return "Mate"
    return f"{value:+} cp"