"""Create random placeholder data so the notebook can be run without the confidential surveys.

Every value is drawn at random from the published survey answer options. Nothing here is derived
from real responses, and the results have no meaning. Run from the repository root:

    python data/make_synthetic_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
OUT = Path(__file__).resolve().parent / 'synthetic'
N_TENANTS, N_BROKERS = 200, 100
OTHER = 'Other (Please Describe)'


def pick(options, n, p=None):
    return rng.choice(np.array(options, dtype=object), n, p=p)


def pick_several(options, n, chance=0.35):
    """Select-all-that-apply answers, stored as comma-separated text; none selected = blank."""
    rows = [[o for o in options if rng.random() < chance] for _ in range(n)]
    return [','.join(r) if r else None for r in rows]


def write(df, name, extra_rows):
    """Write column names below `extra_rows` filler rows, as in the survey exports."""
    df.to_excel(OUT / name, index=False, startrow=extra_rows)


def tenant_data(n):
    yes_no = ['Yes', 'No', 'Unsure', OTHER]
    how_pay = pick(['Water costs are included in rent',
                    'Water bill from property manager (billed separately from rent)',
                    'Water bill from landlord (billed separately from rent)',
                    'Water bill from the utility', OTHER], n, [.45, .2, .15, .1, .1])
    tags = pick(['LL/PM', 'pays water', None], n)
    knows = pick(['Yes, I get a water bill each month', 'Yes, I pay a flat fee for water each month',
                  'Sort of, it comes connected with other utilities (waste and refuse)', 'No', OTHER], n)
    bill = np.where([str(k).startswith(('Yes', 'Sort')) for k in knows], rng.integers(15, 200, n), np.nan)
    hh_size = rng.integers(1, 6, n)
    hh_size[:3] = 0      # the notebook must drop household sizes of zero
    return pd.DataFrame({
        'how_pay': how_pay,
        'how_pay_other': np.where(how_pay == OTHER, tags, None),
        'how_much_pay': knows,
        'bill': bill,
        'use_knowledge': pick(['Yes, I see it on my bill', 'Yes, I read my own meter', 'No, I do not know', OTHER], n),
        'hardship': pick(yes_no, n),
        'cut_forwater': pick(yes_no, n),
        'shutoff': pick_several(['Paid a water bill late', 'Had unpaid water bills',
                                 'Received a notice about a potential water shutoff', 'Experienced a water shutoff'], n, .15),
        'cut_water': pick(['No', 'Unsure', None], n),
        'used_less_for_bills': pick(['Yes', 'No', 'Unsure'], n),
        'conserv_motivation': pick_several(['Cost Savings', 'Environmental / Drought',
                                            'In Response to Landlord Communication', 'Personal Values', OTHER], n),
        'CAP_how_much': pick(['I can already access the water I need', '$0 - $100/year', '$100 - $200/year',
                              '$200 - $300/year', '$300 - $400/year', '$400+ /year', None], n,
                             [.5, .08, .08, .08, .08, .08, .1]),
        'CAP_form': pick(['Funding to my landlord or property management to decrease rent', 'Personal Check', 'Gift card',
                          'Decrease in my water bill', 'Decrease in another utility bill (such as PG&E or Comcast)', OTHER], n),
        'CAP_deter': pick_several(['Don\u2019t want to share personal information', 'Don\u2019t think it will be worth it',
                                   'Hard to find or unclear information about the program', OTHER], n),
        'rent': pick(['$0', '$1- $1,000', '$1,001 - $2,000', '$2,001 - $3,000', '$3,001 - $4,000', '$4,001 - $5,000'], n),
        'income': pick(['Less than $20,000', '$20,000 - $34,999', '$35,000 - $49,999', '$50,000 - $74,999',
                        '$75,000 - $99,999', '$100,000 - $125,000', '$125,000 - $150,000', '$150,000 - $175,000',
                        '$175,000 - $200,000', 'More than $200,000', 'Prefer not to answer'], n),
        'hh_size': hh_size,
        'prop_category': pick(['Manufactured Housing Community (MHC)', 'Mobile Home Park', 'Apartment Complex',
                               'Accessory Dwelling Unit (ADU)', 'Condo', 'Single-unit house', 'Multi-unit house', OTHER], n),
        'assistance': pick_several(['Low-Income Home Energy Assistance Program (LIHEAP)', 'PG&E Energy Assistance Program',
                                    'CalFresh', 'Medi-Cal', 'CalWORKs', 'WIC', 'Section 8 Public Housing',
                                    'Supplemental Security Income (SSI)'], n, .15),
        'years_SC': rng.integers(0, 60, n),
        'age': pick(['18-25', '26-30', '31-35', '36-40', '41-45', '46-50', '51-55', '56-60', '61-65', '66+'], n),
        'employment': pick(['Employed for wages or salary', 'Self-Employed', 'Out of work and looking for work',
                            'A homemaker', 'A student', 'Retired', 'Unable to work', 'Self-Employed,Retired',
                            'Out of work and looking for work,A student'], n),
    })


def broker_data(n):
    passes = pick(['Yes', 'No', OTHER, None], n)
    mechanism = pick_several(['Lower the cost of rent',
                              'Adjust the monthly utility bill (if utility bills are paid separate from rent)',
                              'Direct payment to tenant'], n)
    return pd.DataFrame({
        'ResponseId': [f'SYNTHETIC_{i:03d}' for i in range(n)],
        'pm_or_ll': pick(['Landlord', 'Property Manager'], n),
        'submeter': pick(['Yes, all properties have submeters', 'Yes, some properties have submeters',
                          'No, none have submeters', 'Unsure'], n),
        'how_much_pay': pick(['Yes, I track it carefully', 'Yes, I have a general idea',
                              'Sort of, it varies significantly', 'No', OTHER], n),
        'use_knowledge': pick(['Yes, I track usage for all properties', 'Yes, I track usage for some properties',
                               'No, I do not track usage', OTHER], n),
        'pass_CAP': passes,
        'mech_pass_CAP': np.where(passes == 'Yes', np.array(mechanism, dtype=object), None),
        'mech_pass_CAP_other': pick(['Delay rent increase', None], n, [.1, .9]),
    })


def pathway_data(ids):
    customer = {'Included in Rent': 'H2R Tenant', 'Flat Monthly': 'H2R Tenant', 'Variable Metering': 'H2R Tenant',
                'Utility Reads Meter': 'Account Holder', 'Broker Pays': 'Broker'}
    all_ids = [*ids, *ids[:8]]      # some brokers report two pathways
    methods = pick(list(customer), len(all_ids))
    return pd.DataFrame({'Response ID': all_ids, 'Layer 3: Cost Method': methods,
                         'Layer 4: Final Customer': [customer[m] for m in methods]})


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    brokers = broker_data(N_BROKERS)
    write(tenant_data(N_TENANTS), 'tenant_survey.xlsx', extra_rows=2)
    write(brokers, 'broker_survey.xlsx', extra_rows=2)
    write(pathway_data(list(brokers['ResponseId'])), 'broker_pathways.xlsx', extra_rows=0)
    print(f'Placeholder data written to {OUT}')
