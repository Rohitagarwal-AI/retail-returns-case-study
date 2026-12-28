# Improving the Product Returns Process at a Retail Store

> **Project type:** Self-initiated learning case study. All records are synthetic. No interviews, clients, real company data, or measured business impact are represented here.

The [published case study site](https://retail-returns-case-study.onrender.com/) is built from these project files with MkDocs Material.

## Problem

For this exercise, assume a retail store handles returns through a partly manual process. Staff may need to check policy, record the reason, decide where the item goes, and complete a refund or exchange. Missing information or unclear handoffs could make the experience inconsistent. This is a working hypothesis, not an observed store process.

## Objective

Propose a clear, traceable return process and show how a small dataset could help a store understand return patterns. The project does not claim that the recommendations have been implemented or improved real performance.

## Scope

- One retail store's in-store return journey, from request to refund or exchange and item disposition.
- A synthetic sample of 500 purchased items, with a returned flag and return details where applicable.
- Simple category and region return rates, plus the mix of reasons among returned items.
- No real customer identities, payment details, store records, or interviews.

## My approach

1. State the problem and assumptions before proposing requirements.
2. Map an illustrative current process and a proposed future process.
3. Describe the gaps, requirements, user stories, and success measures.
4. Generate reproducible synthetic data with Python.
5. Use SQLite-compatible SQL to calculate the metrics and report those results below.

## Data notes

- One row represents one purchased item. `returned` is `1` for a returned item and `0` otherwise.
- The CSV includes an item ID, purchase date, region, category, item price, return flag, return date, and reason.
- Return date and reason are blank when an item was not returned.
- The generator creates 25 items for each category-region pair and uses a fixed synthetic return count for each pair. This keeps comparisons easy to explain; the counts do not describe real customer behavior.
- No names, contact details, receipts, or payment information are included.

## Findings from the synthetic sample

The dataset contains **500 item records**, including **49 returns**. The return rate is returned items divided by all item records. Reason results show the share of returned items by reason; a return rate by reason would need a defined population for each reason and is not calculated here.

| Category | Items | Returned | Return rate |
| --- | ---: | ---: | ---: |
| Beauty | 100 | 8 | 8.00% |
| Clothing | 100 | 12 | 12.00% |
| Electronics | 100 | 16 | 16.00% |
| Grocery | 100 | 4 | 4.00% |
| Home | 100 | 9 | 9.00% |

| Region | Items | Returned | Return rate |
| --- | ---: | ---: | ---: |
| East | 125 | 13 | 10.40% |
| North | 125 | 12 | 9.60% |
| South | 125 | 12 | 9.60% |
| West | 125 | 12 | 9.60% |

| Return reason | Returned items | Share of returns |
| --- | ---: | ---: |
| Changed mind | 10 | 20.41% |
| Damaged item | 9 | 18.37% |
| Quality concern | 13 | 26.53% |
| Size or fit | 9 | 18.37% |
| Wrong item | 8 | 16.33% |

These are properties of the generated sample, not findings about a real retailer. Small sample differences should not be treated as stable trends.

## Recommendations

1. Use a short, consistent checklist to capture the sale, eligibility, return reason, item condition, and requested resolution.
2. Let staff complete standard in-policy returns with clear guidance; send exceptions to a manager with a reason for review.
3. Give each approved return a reference ID and status so the refund or exchange can be tracked.
4. Record whether an item is restocked, inspected, or held aside, and update inventory at the same time.
5. Review category and region return rates alongside reason mix each month. Treat changes as prompts for investigation, not proof of cause.

## Files

- [Business requirements (BRD)](BRD.md)
- [Current and improved process maps](process_maps.md)
- [Gap analysis](gap_analysis.md)
- [User stories and acceptance criteria](user_stories.md)
- [Synthetic return data (CSV)](data/returns.csv)
- [Data generator](scripts/generate_returns.py)
- [SQL analysis](analysis.sql)
- [SQL runner](scripts/run_analysis.py)
- [Stakeholder questions](stakeholder_questions.md)

## Run it

From this folder, with Python 3 installed:

```bash
python3 scripts/generate_returns.py
python3 scripts/run_analysis.py
```

The generator uses a fixed random seed, so it recreates the same 500 synthetic rows. The runner loads the CSV into a temporary in-memory SQLite table and executes the queries in `analysis.sql`.
