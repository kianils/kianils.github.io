---
title: "GlucoFlow"
summary: "Cloud-native continuous-glucose-monitor pipeline on AWS: three messy sources into a Bronze/Silver/Gold S3 lake with schema-on-write validation, row-level lineage and an Athena + Bedrock query layer."
category: "Data engineering · AWS"
order: 10
featured: true
stack: ["Python", "AWS S3", "AWS Glue", "Athena", "Pydantic", "boto3", "Bedrock"]
repo: https://github.com/kianils/Glucoflow
---

## Overview

GlucoFlow ingests, validates and analyzes Continuous Glucose Monitor (CGM) data from several sources that disagree with one another on format, units and quality. Data moves through a medallion architecture on AWS: raw files land in **Bronze**, get validated into a canonical schema in **Silver**, and are aggregated into Athena-ready tables in **Gold**. A natural-language layer on Amazon Bedrock sits on top, so a clinician can ask questions without writing SQL.

## Architecture

```
Shanghai .xlsx   simglucose .csv   Dexcom-style .csv (messy)
        \              |              /
         └──── Bronze S3 (raw, Hive-partitioned JSONL)
                       │
              AWS Glue → Silver S3 (validated, canonical rows)
                       │
              AWS Glue → Gold S3 (aggregated, Athena-ready)
                       │
              Athena → query layer → Bedrock natural-language interface
```

## Sources

| Source | Format | Role |
|--------|--------|------|
| Shanghai T1DM / T2DM | Multi-sheet `.xlsx` | Real clinical CGM data; the baseline for analysis |
| simglucose | `.csv` | Clean, reproducible synthetic data for gap-filling |
| Dexcom-style export | `.csv` (deliberately messy) | Robustness testing against a real consumer device format |

## What's in it

- **Schema-on-write validation.** Every row is parsed into a Pydantic canonical model before it reaches Silver; rows that fail are kept out instead of silently coerced.
- **Row-level lineage.** Each canonical row carries the source file and position it came from, so any Gold number can be traced back to raw input.
- **Least-privilege infrastructure.** Buckets, Glue catalog and IAM policy are provisioned and torn down by script, scoped to exactly what the pipeline touches.
- **Downstream uses.** Modules for CDISC-style mapping, clinical-trial eligibility screening, PDF patient reports and an MCP server for tool access to the data.

## Stack

Python, boto3, Pydantic, Pandas, AWS S3, AWS Glue, Amazon Athena, Amazon Bedrock, IAM.
