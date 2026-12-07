---
title: "Counter-Rendering TikTok"
summary: "Browser-only app that parses a user's TikTok data export and shows what the platform kept, normalized, inferred and dropped, alongside a separate ML research track on engagement patterns."
category: "Data products · ML"
order: 40
featured: true
stack: ["TypeScript", "Next.js", "React", "Python", "scikit-learn"]
repo: https://github.com/kianils/tiktok-rendering
---

## Overview

Most people have a vague sense that apps like TikTok "know" them. This project makes that specific. You drop in the ZIP export TikTok provides, and the app parses it **entirely in the browser** (the file never leaves your machine) and shows how your activity was *rendered* into typed, sortable data.

The framing comes from Shoshana Zuboff's idea that platforms don't just record behavior; they reduce it to fields a machine can rank, and most of the human context is dropped along the way.

## What the app shows

- **Operational rendering.** For each event, which fields were preserved, normalized, inferred from nearby rows (such as session membership), or dropped entirely.
- **Behavioral surplus.** A row-level score flagging interactions where the platform captured more than the action seemed to require.
- **Temporal surplus density.** Event counts in trailing windows (last hour, day, week), so late-night bursts stand out instead of disappearing into averages.
- **Mitigation suggestions.** Pointers to TikTok's own settings, chosen from patterns actually found in the export.
- **Downloadable JSON report** of everything shown on screen.

## Research track

A separate set of notebooks covers EDA, preprocessing, model training and hyperparameter tuning (logistic regression, random forest and AdaBoost) on public engagement datasets. Those models are intentionally **not** used on anyone's personal export: what the app shows about your archive stays separate from what a model would guess about a generic user.

## Privacy by design

Parsing is local-only. No server, no upload, no retention. The README is explicit about what the app can't claim: it does not reverse-engineer TikTok's ranking model or infer a user's emotional state.

## Stack

TypeScript, Next.js, React, Tailwind CSS, JSZip; Python, Pandas, scikit-learn and Jupyter for the research track.
