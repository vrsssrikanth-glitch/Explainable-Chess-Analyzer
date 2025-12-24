"""
visualization.py
----------------
Visualization utilities for evaluation trends and board rendering.
"""

import matplotlib.pyplot as plt
import chess
import chess.svg

def plot_evaluation_curve(evaluations):
    """
    Plots centipawn evaluation curve (White POV).
    """
    fig, ax = plt.subplots(figsize=(8, 3))
    ax.plot(range(1, len(evaluations) + 1), evaluations, marker="o")
    ax.axhline(0, color="gray", linestyle="--", linewidth=0.8)
    ax.set_xlabel("Ply")
    ax.set_ylabel("Evaluation (cp)")
    ax.grid(True, linestyle="--", alpha=0.4)
    return fig


def render_board(board: chess.Board, last_move=None):
    """
    Returns SVG of the current board position.
    """
    return chess.svg.board(
        board=board,
        lastmove=last_move,
        size=480
    )