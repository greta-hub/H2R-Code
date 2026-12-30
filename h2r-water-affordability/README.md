# Water Affordability and Assistance for Households Without Utility Accounts

Analysis code for the paper by Greta Markey, Jennifer Skerker, Khalid K. Osman and Sarah Fletcher (Stanford University), conducted in partnership with the Santa Cruz Water Department.

Many renters pay for water through a landlord or property manager (a *broker*) and have no account with the water utility. These *hard-to-reach* (H2R) households are often missed by affordability assessments and customer assistance programs (CAPs). Using surveys of 103 H2R residents and 70 brokers in Santa Cruz, California, the code:

1. describes how brokers pass on water costs, and how that affects what residents know about their water cost and use
2. builds and tests an experiential cost-burden index that does not require a water bill
3. compares CAP eligibility rules, enrollment barriers and ways of delivering assistance

## Contents

| File | Purpose |
|---|---|
| `H2R_analysis.ipynb` | All analysis, tables and figures, in the order of the paper |
| `data/README.md` | Data access, required files and columns, and coding decisions |
| `data/make_synthetic_data.py` | Creates random placeholder data so the code can be run without the surveys |
| `requirements.txt` | Package versions |

## Data availability

**The survey data are confidential under IRB approval and are not included.** By default, the notebook runs on random placeholder data. This shows that the code works and what it produces, but the numbers are meaningless and will not match the paper. Reproducing the published values requires the confidential data.

## Running the code

Requires Python 3.12. From the repository folder:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab H2R_analysis.ipynb
```

Then choose **Run > Run All Cells**. Placeholder data are created on the first run, and figures are saved to `figures/`.

To use the survey data (authorized researchers only), put the three files described in `data/README.md` in `data/private/` and set `USE_SYNTHETIC_DATA = False` in the first code cell.

## Where each result is produced

| Paper | Notebook section |
|---|---|
| Results 3.1: billing pathway counts and tests | 3 |
| Results 3.2, Figure 3 | 4 |
| Results 3.3, Figure 4 | 5.3 |
| Results 3.3, Figure 5 | 5.4 |
| Results 3.4, Figure 6 | 6.1 |
| Results 3.4, Figure 7 | 6.2 |
| SI Table S2.1, Figure S2.1: bundled water bills | 7.1 |
| SI S3: collinearity, correlations, elastic net | 5.1–5.2 |
| SI Table S5.1: household characteristics, rent-to-income ratio | 7.2 |
| SI Figure S6.1: per-person income increment | 7.3 |
| SI Figure S6.2: combined eligibility | 7.4 |

### Not reproduced by this code

- **Figure 2 and SI Figure S4.1** (billing pathway diagrams), including the property weighting in SI S4. Section 3 reproduces the main pathway counts behind Figure 2.
- **Table 1** (lease excerpts) and focus group themes, which are qualitative.
- **Response screening** (SI S2.1), which used identifying information. The notebook starts from the screened responses.

## Key results to check against

With the survey data, the notebook should give:

| Result | Value |
|---|---|
| H2R residents / brokers / reported pathways | 103 / 70 / 78 |
| Pathways reaching H2R residents that are included in rent | 48 of 65 (74%) |
| Residents who know their water cost, rent vs billed separately | 4% vs 96% |
| Brokers who know their water cost / use | 89% / 53% |
| Cost-burdened H2R residents | 57 of 103 (55%) |
| Median AR, burdened vs unburdened (n = 28) | 1.62% vs 0.41% |
| Exclusion / inclusion error, any assistance program (n = 93) | 4% / 36% |

## Citation

Please cite the paper: Markey G, Skerker J, Osman K K and Fletcher S. *Water Affordability and Assistance for Households Without Utility Accounts*. Publication details will be added.

## Contact

Contact the corresponding authors, Greta Markey and Sarah Fletcher, Civil and Environmental Engineering, Stanford University.

This work was funded by the Stanford Office for Community Engagement and is based upon work supported by the NSF under grant no. 2337668.
