# DS 208 Final Presentation Guide

**Working title:** Credit Card Spending Patterns: An Exploratory Data Analysis

## 1. Question
How do purchase amounts and spending patterns vary by merchant category and time?

## 2. Data
- 786,363 original records; 745,193 purchase records retained.
- The source and sampling process cannot be established from the attached file.
- Sensitive card/account identifiers and CVV-like fields were excluded from the packaged analysis data.
- Purchases are analyzed separately from reversals and address-verification events.

## 3. Method
- pandas: load, inspect, validate and filter purchases.
- NumPy and Matplotlib: descriptive statistics and charts.
- Groupby: merchant-category and time comparisons.
- Bootstrap: demonstrate variation in weekend-minus-weekday average transaction amount, with limitations.
- Reproducibility: dependency file and automated tests.

## 4. Finding
- Transaction amounts are right-skewed.
- Online retail has the highest total recorded purchase amount.
- Weekend mean purchase amount is about 0.71 units higher than weekday mean in these records. The magnitude is small relative to transaction-level variation.
- These findings describe the attached records only.

## 5. Limitation
- Provenance, currency and representativeness are unknown.
- The data may be synthetic or curated.
- Repeat transactions from the same person may violate independence assumptions in naive bootstrap intervals.
- Correlation and group differences cannot establish causation.

## Demo and Q&A
- Show the notebook running from top to bottom.
- Explain why only `PURCHASE` records are used.
- Explain why median and mean differ in a skewed distribution.
- Explain why the bootstrap interval should not be treated as a national estimate.
- Show the validation checks and the `tests/` folder.
