---
title: "NovaCart ETL & Star-Schema Warehouse"
summary: "Idempotent ETL pipeline that lands three source systems through Bronze/Silver/Gold layers into a star-schema warehouse, with row quarantine, SCD Type 2 history and incremental loads."
category: "Data engineering · Warehousing"
order: 20
featured: true
stack: ["Python", "SQL", "SQLite", "Pandas"]
---

## Overview

NovaCart is a retail-style warehouse built the way a production one should be: re-runnable without side effects, explicit about bad data, and able to answer "what did this look like last month?"

Three source systems, delivered as **CSV**, **JSON** and a **SQL** database, are ingested into Bronze, cleaned and conformed in Silver, and modeled into a **star schema** in Gold.

## Design decisions

- **Idempotent loads.** Running the pipeline twice on the same input produces the same warehouse. Incremental runs process only new and changed records.
- **Schema validation and row quarantine.** Records that fail validation are quarantined rather than dropped or forced through, so data issues are visible and recoverable.
- **Slowly changing dimensions.** Dimensions keep **SCD Type 2** history (effective-from / effective-to and a current flag), so facts join to the dimension values that were true at the time.
- **Dimensional model.** A central fact table with conformed dimensions, designed for straightforward analytical SQL.

## Stack

Python, Pandas, SQL, SQLite.
