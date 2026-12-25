# lab

Interactive radar and EM calculators and simulations that run in the browser, with an AI tutor that explains each result.

**Status: planned.** No code yet.

## What it will do

- Let you change the inputs of a classic calculation, such as the radar range equation or a link budget, and see the result update.
- Show the working: every number comes with the formula, the units and the assumptions behind it.
- Answer questions about a result in plain language, grounded in the calculation that produced it.

## First milestone

Five calculators, each tested against published worked examples:

1. Radar range equation
2. Link budget and free-space path loss
3. Antenna gain and beamwidth
4. Range and Doppler resolution for a pulsed waveform
5. Far-field distance and power density

## Principles

- Calculations run as plain, testable code. The AI tutor explains results; it never produces the numbers.
- Every formula cites its source.
- Nothing here transmits or controls hardware.

## Open questions

- Which exposure-limit tables can be shipped. The ICNIRP 2020 tables are published under CC BY-NC-ND, so they need permission before any commercial use.
