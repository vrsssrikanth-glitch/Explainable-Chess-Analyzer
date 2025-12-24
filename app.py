import streamlit as st
import chess
import matplotlib.pyplot as plt
import pandas as pd
from collections import Counter

from engine import EngineWrapper
from analysis import classify_move
from parser import extract_san_moves
from visualization import plot_evaluation_curve, render_board
from utils import mover_from_ply, format_cp

# --------------------------------------------------
# Streamlit setup
# --------------------------------------------------
st.set_page_config(page_title="Explainable Chess Analyzer", layout="wide")
st.title("♟️ Explainable Chess Move Analyzer")

engine = EngineWrapper(depth=12)
text = st.text_area("Paste PGN or SAN moves")

# --------------------------------------------------
# Main analysis
# --------------------------------------------------
if st.button("Analyze"):
    moves = extract_san_moves(text)
    board = chess.Board()

    evals = []
    prev_eval = 0

    mover_relative_deltas = []   # for Figure 3
    move_labels = []             # for Table 1

    for ply, san in enumerate(moves, start=1):
        try:
            move = board.parse_san(san)
        except ValueError:
            st.error(f"Invalid SAN move: {san}")
            break

        board.push(move)

        curr_eval = engine.evaluate(board)
        mover = mover_from_ply(ply)

        label, delta = classify_move(prev_eval, curr_eval, mover)

        # Store values for figures/tables
        if delta is not None:
            mover_relative_deltas.append(delta)
            move_labels.append(label if label else "Good/Neutral")

        st.write(
            f"Move {ply} ({mover}): {san} | "
            f"Eval: {format_cp(curr_eval)} | "
            f"{label if label else 'Neutral'}"
        )

        evals.append(curr_eval)
        prev_eval = curr_eval

    # --------------------------------------------------
    # Existing evaluation curve
    # --------------------------------------------------
    st.subheader("Evaluation Curve")
    st.pyplot(plot_evaluation_curve(evals))

    # --------------------------------------------------
    # Board visualization
    # --------------------------------------------------
    st.subheader("Final Board Position")
    st.components.v1.html(render_board(board), height=500)

    # --------------------------------------------------
    # Figure 3: Distribution of mover-relative deltas
    # --------------------------------------------------
    if mover_relative_deltas:
        abs_deltas = [abs(d) for d in mover_relative_deltas]

        fig, ax = plt.subplots(figsize=(6, 4))
        ax.hist(abs_deltas, bins=20)
        ax.set_xlabel("Absolute mover-relative evaluation change (centipawns)")
        ax.set_ylabel("Frequency")
        ax.set_title("Distribution of mover-relative evaluation changes")

        plt.tight_layout()
        plt.savefig("Figure_3_distribution.png", dpi=300)

        st.subheader("Figure 3: Mover-relative Evaluation Change Distribution")
        st.pyplot(fig)

    # --------------------------------------------------
    # Table 1: Move classification counts
    # --------------------------------------------------
    if move_labels:
        counts = Counter(move_labels)

        df = pd.DataFrame({
            "Move Classification": counts.keys(),
            "Count": counts.values()
        })

        df.to_csv("Table_1_classification.csv", index=False)

        st.subheader("Table 1: Move Classification Summary")
        st.dataframe(df)

# --------------------------------------------------
# Cleanup
# --------------------------------------------------
engine.close()