# Vibration Trend Classifier

A compact, standard-library-only Python classifier for irregular vibration-amplitude readings. It reports one of `sustained_rise`, `step_stable`, `spike_recovery`, `no_change`, or `insufficient_data`, plus an estimated onset time when a confirmed change is present.

## How it works

It works in log space so relative amplitude changes are comparable across scales. It filters low inactive readings and isolated glitches, compares levels on either side of candidate departures, and distinguishes a persistent rise or step from a recovering spike. Minimum reading-count and time-span rules are applied before a change is reported.

## Run

Put a UTF-8 JSON file such as `/input/sample.in` in `MAKEFUN_INPUT_DIR` (default `/input`). It must contain equal-length `timestamps` and `values` arrays. Run `python3 main.py`; it writes `/output/sample.out` (or the corresponding configured output directory) with exactly `label` and `onset_time` keys. No dependencies beyond Python's standard library are required.

## Bounty

Built for [Vibration Trend Classification and Onset Estimation](https://make.fun/c/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08).
