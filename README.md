# Vibration Trend Classifier

A small Python program that classifies an irregular vibration-amplitude series and estimates when a confirmed baseline change began.

## How it works

It works in log space, filters inactive floor readings and isolated glitches, then compares robust level and trend summaries across the series. It checks the minimum-history rules before reporting a change.

## Run

Place one JSON input file in `MAKEFUN_INPUT_DIR` (default `/input`) with `timestamps` and `values` arrays. Run `python3 main.py`; the result is written to the same stem in `MAKEFUN_OUTPUT_DIR` (default `/output`).

## Bounty

Built for [Vibration Trend Classification and Onset Estimation](https://make.fun/c/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08).
