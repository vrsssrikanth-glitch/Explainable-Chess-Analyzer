"""
engine.py
---------
Chess engine abstraction for evaluation.
Supports Stockfish with graceful fallback.
"""

import chess
import chess.engine

class EngineWrapper:
    """
    Wrapper for chess engine evaluation.
    Ensures reproducibility and graceful degradation.
    """

    def __init__(self, engine_path: str = "stockfish", depth: int = 12):
        self.depth = depth
        self.engine = None
        self.available = False

        try:
            self.engine = chess.engine.SimpleEngine.popen_uci(engine_path)
            self.available = True
        except Exception:
            self.engine = None
            self.available = False

    def evaluate(self, board: chess.Board) -> int:
        """
        Returns centipawn evaluation (White POV).
        """
        if self.available:
            try:
                info = self.engine.analyse(
                    board,
                    chess.engine.Limit(depth=self.depth)
                )
                score = info["score"].white()
                if score.is_mate():
                    return 100000 if score.mate() > 0 else -100000
                return score.score()
            except Exception:
                pass

        return self.material_fallback(board)

    @staticmethod
    def material_fallback(board: chess.Board) -> int:
        """
        Simple deterministic material evaluation (fallback).
        """
        values = {
            chess.PAWN: 1,
            chess.KNIGHT: 3,
            chess.BISHOP: 3,
            chess.ROOK: 5,
            chess.QUEEN: 9
        }
        white = sum(len(board.pieces(p, chess.WHITE)) * v for p, v in values.items())
        black = sum(len(board.pieces(p, chess.BLACK)) * v for p, v in values.items())
        return (white - black) * 100

    def close(self):
        if self.engine:
            self.engine.quit()