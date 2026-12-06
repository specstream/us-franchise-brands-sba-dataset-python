# US Franchise Brands SBA Directory 2026 (Full Clean Dataset)

Complete, zero PII release of **2,657 US franchise brands** from the US Small Business Administration (SBA) Franchise Directory. Every record includes SBA franchise identifier code, brand name, category, FTC definition status, franchisor certification status, code start date, recertified date, and lender notes.

## Full live directory and API

* Browse SBA franchise brands by category and year on SpecStream: https://specstream.ai/data/us-franchise-brands
* Query live franchise data by API or MCP ($2 free credit, no card): https://specstream.ai/signup?src=hf-sba-franchises
* Pricing and Pro Pass ($49/month): https://specstream.ai/pricing
* Python helper repo: https://github.com/specstream/us-franchise-brands-sba-dataset-python
* Kaggle mirror: https://www.kaggle.com/datasets/specstream/us-franchise-brands-sba-2026

## Dataset snapshot

* Rows: 2,657 SBA eligible franchise brands (complete clean directory)
* Top categories: Uncategorized (1128), Home services (192), Fuel and convenience (189), Hotels (150), Restaurants (113)
* Formats: CSV and Parquet (`data/us_franchise_brands_sba_2026.csv`, `data/us_franchise_brands_sba_2026.parquet`)
* Privacy: Zero personal emails, zero phone numbers, public SBA directory fields only

## Columns

| Column | Description |
| --- | --- |
| `sba_franchise_code` | Official SBA franchise identifier code |
| `brand` | Franchise brand name |
| `category` | SBA franchise industry category |
| `meets_ftc_definition` | Whether the brand meets the FTC franchise definition |
| `franchisor_certification` | Whether franchisor certification is on file |
| `code_start_date` | Date the SBA identifier code started |
| `recertified_date` | Most recent recertification date |
| `sba_notes_to_lenders` | SBA underwriting notes for lenders |
| `sba_reference_number` | SBA internal directory reference number |
| `directory_date` | Official SBA directory publication date |
| `source_url` | Official SBA Franchise Directory source URL |

## Run locally (stdlib only)

```bash
git clone https://github.com/specstream/us-franchise-brands-sba-dataset-python
cd us-franchise-brands-sba-dataset-python
python3 sba_franchise_lookup.py --summary
python3 sba_franchise_lookup.py --limit 5
```

## Quick Python lookup

```python
import pandas as pd

df = pd.read_parquet("hf://datasets/SpecStreamAI/us-franchise-brands-sba-2026/data/us_franchise_brands_sba_2026.parquet")
print(df["category"].value_counts().head(10))
```

## Source and license

Built from the public US Small Business Administration (SBA) Franchise Directory, curated by SpecStream (https://specstream.ai) under CC BY 4.0. Zero personal emails or phone numbers.
