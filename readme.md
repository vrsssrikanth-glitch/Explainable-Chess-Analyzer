# Explainable Chess Analyzer

This project implements an explainable chess move analysis system using
a modular architecture.

## Modules
- engine.py: Chess engine abstraction with fallback
- parser.py: PGN/SAN move extraction
- analysis.py: Move classification logic
- visualization.py: Graphs and board rendering
- utils.py: Shared helper utilities
- app.py: Streamlit interface

## Reproducibility
- Fixed engine depth
- Deterministic fallback evaluation
- No stochastic components

## Execution
```bash
pip install -r requirements.txt
streamlit run app.py