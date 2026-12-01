# Gaylord Lake-Crossing Case Study

Independent case study of the 20 May 2022 Gaylord, MI EF3 tornado, focused on how the parent convective line evolved crossing Lake Michigan and what supported tornadogenesis inland.

## Layout
- `main.tex`, `sections/`, `references.bib`: the paper (compiles in Overleaf or with `latexmk -pdf main.tex`)
- `figures/`: vector PDFs written by the analysis scripts (committed)
- `analysis/`: Python scripts; `config.py` holds shared constants, `make_figNN_*.py` build one figure each
- `data/`: raw and processed data (not committed; rerun the `fetch_*` scripts)
- `notes/research_log.md`: dated working log

## Setup
    conda env create -f environment.yml
    conda activate gaylord
    cd analysis && python fetch_radar.py

ERA5 needs a free Copernicus CDS account and API key.

## Overleaf + GitHub
Push this repo to GitHub, then in Overleaf use New Project -> Import from GitHub, and set `main.tex` as the main document. Overleaf ignores the Python and data folders.
