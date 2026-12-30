# Data

The survey responses are confidential under Stanford IRB approval and are not shared here. **Never commit files from `data/private/`.** The repository's `.gitignore` blocks that folder and all spreadsheet files.

The complete survey instruments are in Section S1 of the Supplementary Information.

## Required files

Place these in `data/private/`. Extra columns are ignored: the notebook reads only the columns listed below, so contact details are never loaded.

- `tenant_survey.xlsx`: one row per resident response. Column names are in the **third** row.
- `broker_survey.xlsx`: one row per broker. Column names are in the **third** row.
- `broker_pathways.xlsx`: one row per billing pathway a broker reported. Column names are in the **first** row.

### `tenant_survey.xlsx`

Q numbers follow SI Table S3.1. Select-all answers are stored as comma-separated text.

| Column | Content |
|---|---|
| `how_pay` | How the resident pays for water |
| `how_pay_other` | Hand-coded tag for "Other" answers: contains `LL/PM` (billed through a landlord or property manager) or `pays water` (other arrangement) |
| `how_pay_text` | Optional: description of an "Other" answer |
| `how_much_pay` | Knows monthly water cost |
| `bill` | Average monthly water cost ($) |
| `use_knowledge` | Knows monthly water use |
| `hardship` | Hardship paying for needed water, past year (Q8) |
| `cut_forwater` | Cut other expenses to pay for water, past year (Q9) |
| `shutoff` | Late or unpaid bills, shutoff notices, shutoffs, past year (Q10, select all) |
| `cut_water` | Did not pay water bill to afford other expenses, past year (Q11) |
| `used_less_for_bills` | Ever used less water to keep bills low (Q12) |
| `conserv_motivation` | Reasons for conserving water (Q18, select all) |
| `CAP_how_much` | Annual assistance that would allow access to needed water (Q20) |
| `CAP_form` | Most helpful form of assistance |
| `CAP_deter` | What would deter enrollment (select all) |
| `rent`, `income` | Monthly rent and annual household income brackets |
| `hh_size` | Number of people in household |
| `prop_category` | Property type |
| `assistance` | Assistance programs the household qualifies for (select all) |
| `years_SC` | Years lived in Santa Cruz |
| `age`, `employment` | Age bracket; employment status (select all) |

### `broker_survey.xlsx`

| Column | Content |
|---|---|
| `ResponseId` | Response identifier, used only to link to `broker_pathways.xlsx` |
| `pm_or_ll` | `Landlord` or `Property Manager` |
| `submeter` | Whether any properties have submeters |
| `how_much_pay`, `use_knowledge` | Knows monthly water cost; tracks water use |
| `pass_CAP` | Would pass assistance through to tenants |
| `mech_pass_CAP` | How assistance would be passed through (select all) |
| `mech_pass_CAP_other` | Hand-coded "Other" mechanism; `Delay rent increase` is used |

### `broker_pathways.xlsx`

| Column | Content |
|---|---|
| `Response ID` | Matches `ResponseId` |
| `Layer 3: Cost Method` | Hand-coded: `Included in Rent`, `Flat Monthly`, `Variable Metering`, `Utility Reads Meter`, `Broker Pays` |
| `Layer 4: Final Customer` | Who ultimately pays |

## Coding decisions that affect results

| Topic | Rule |
|---|---|
| H2R sample | Excludes residents billed directly by the utility and those whose arrangement was other or could not be classified |
| Knows water cost | "Yes" or "Sort of" counts as knowing, for residents and brokers |
| Knows water use | Any "Yes" answer; for brokers this includes tracking only some properties |
| Hardship | Only "Yes" counts; "Unsure", "Other" and blank do not |
| Self-reported need | Any annual dollar bracket, including "$0 - $100/year"; "I can already access the water I need" and blank do not count |
| Cost-burdened | Hardship **or** self-reported need |
| Income | Approximate bracket midpoint; "Less than $20,000" = $20,000 and "More than $200,000" = $200,000 |
| Water-only bill | Halved when water is combined with other utilities ("Sort of") |
| Affordability ratio | Annual water cost / annual income; values above 100% are excluded |
| Assistance | No program selected = does not qualify; any answer, including "Other", counts toward "any program" |
| Rent-to-income ratio | $0 rents and ratios above 200% are excluded |
| Eligibility sample | Requires reported income and a household size above zero |
