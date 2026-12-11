# DS 208 Integrative Project: Credit Card Spending Analytics

**Question:** How do purchase amounts and spending patterns vary by merchant category and time?

## Contents
- `data/raw/transactions.csv`: analysis-ready copy of the attached CSV, retaining only the six fields needed for this project. Sensitive card/account identifiers and CVV-like columns were excluded before packaging. The original uploaded CSV is not included.
- `notebooks/01_credit_card_spending.ipynb`: complete executed analysis, charts, interpretations, findings, and limitations. This is the main deliverable.
- `src/pipeline.py`: reusable loading, filtering, grouping and validation functions.
- `tests/test_pipeline.py`: automated tests using small sample fixtures.
- `requirements.txt`: pinned dependencies.
- `.gitignore`: local generated files excluded from version control.

## Running the notebook
1. Extract this ZIP, preserving the folder structure.
2. From the project root, create/activate a Python virtual environment (recommended).
3. Install dependencies: `python -m pip install -r requirements.txt`.
4. Open `notebooks/01_credit_card_spending.ipynb` in VS Code or Jupyter.
5. Select the environment's Python kernel and **Run All**. The notebook finds the CSV at `../data/raw/transactions.csv` when started from the `notebooks` folder.
6. Run automated tests from the project root: `python -m unittest discover -s tests -v`.

The notebook can run independently of the `src/` module so its analysis remains readable and self-contained. `src/` demonstrates the modular-programming and testing techniques from the course and provides equivalent reusable helpers.

## DS 208 alignment
- Weeks 2–5: Python fundamentals, NumPy and functions
- Weeks 6–7: pandas data preparation and aggregation
- Week 8: Matplotlib visualizations
- Week 9: reading CSV data
- Week 11: dependencies, testing and reproducibility
- Week 12: integrated question, data, method, finding and limitation

## Limitations
The uploaded file's original source, sampling methodology and currency have not been established. It is **not confirmed to be Federal Reserve survey data**. Analysis uses `PURCHASE` transactions only, not reversals or address verification events. The bootstrap demonstration resamples transactions as if independent, though repeat cardholders may violate that assumption. Findings describe the attached records only.

## Presentation
See `PRESENTATION_GUIDE.md` for the Week 12 five-part talk structure.

## Submission checklist
- [ ] Run notebook top-to-bottom without errors
- [ ] Review all interpretations and charts
- [ ] Run automated tests
- [ ] Verify dataset-sharing permission and sanitize if publishing
- [ ] Commit README, notebook, source and tests to Git
- [ ] Prepare presentation with question → data → method → finding → limitation
