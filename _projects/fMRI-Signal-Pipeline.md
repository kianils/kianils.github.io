---
title: "fMRI Physiological Signal Pipeline"
summary: "End-to-end pipeline that aligns irregularly sampled physiological signals with neuroimaging data and turns them into ML-ready datasets."
category: "Data engineering · Research"
order: 30
featured: true
stack: ["Python", "Pandas", "NumPy"]
---

## Overview

Physiological recordings captured alongside fMRI scans are sampled at different, often irregular rates, and they rarely line up cleanly with scan timing. This pipeline handles that synchronization end to end so the result can go straight into modeling.

## Stages

1. **Preprocessing.** Load raw signals, handle gaps and artifacts, and resample onto a common timeline aligned with scan acquisition.
2. **Feature extraction.** Derive per-window features from each signal for downstream analysis.
3. **Dataset generation.** Write consistent, ML-ready datasets so experiments start from the same inputs every time.

## Stack

Python, Pandas, NumPy.
