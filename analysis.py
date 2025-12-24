"""
analysis.py
-----------
Move evaluation and error classification logic.
"""

def classify_move(prev_eval: int, curr_eval: int, mover: str):
    """
    Classifies a move based on evaluation swing.
    """
    delta = curr_eval - prev_eval
    mover_delta = delta if mover == "White" else -delta

    if mover_delta <= -200:
        return "Blunder", mover_delta
    elif mover_delta <= -80:
        return "Mistake", mover_delta
    elif mover_delta <= -30:
        return "Inaccuracy", mover_delta
    elif mover_delta >= 30:
        return "Good", mover_delta
    return None, mover_delta