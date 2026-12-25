# mainlobe

Open software for electromagnetic sensing systems (radar, RF and synthetic aperture radar) and for the engineering process used to build and test them.

> **Status: early stage.** Research and scoping are in progress. There is no released code yet, and the tracks below are candidates, not commitments.

## Why

Good tools for electromagnetic (EM) systems exist, but most are costly desktop suites or libraries that assume years of background. mainlobe aims at the space in between: tools that run in a browser or from a command line, explain what they compute, and can be driven by AI agents as well as by people.

## Candidate tracks

mainlobe is an umbrella for several small projects that live in this one repository.

| Track | Idea | Status |
|---|---|---|
| `lab` | Interactive radar and EM calculators and simulations in the browser, with an AI tutor that explains each result | Candidate |
| `agents` | An agent interface (MCP) for open-source EM solvers, with checks that catch wrong results, and a benchmark for such agents | Candidate |
| `sar` | Natural-language questions over open SAR archives such as Sentinel-1 and NISAR, answered by running real processing jobs | Candidate |
| `se` | A requirements and verification workspace based on the NASA Systems Engineering Handbook | Candidate |

The list will be narrowed once scoping is done. Each track gets its own folder and README when work on it starts.

## Scope

In scope: modeling and simulation, test and evaluation, education, standards-based calculation, and analysis of openly available Earth observation data.

Out of scope: jamming, spoofing, or any tooling meant to interfere with or attack real systems, and anything that transmits on the air.

## Background reading

The project grew out of these public references. They are not redistributed in this repository.

- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/), NASA/SP-2016-6105 Rev2.
- [ICNIRP Guidelines for Limiting Exposure to Electromagnetic Fields (100 kHz to 300 GHz)](https://www.icnirp.org/en/publications/article/rf-guidelines-2020.html), 2020.
- [The SAR Handbook: Comprehensive Methodologies for Forest Monitoring and Biomass Estimation](https://doi.org/10.25966/nr2c-s697), SERVIR Global, 2019.
- Delaney and Ward, "Radar Development at Lincoln Laboratory: An Overview of the First Fifty Years", *Lincoln Laboratory Journal*, vol. 12, no. 2, 2000.
- Zurn et al., "Using Digital Twins to Tame the Testing of AI/ML Systems", Naval Postgraduate School Acquisition Research Symposium, SYM-AM-23-105, 2023.

## License

No license has been chosen yet. Until one is added, all rights are reserved.
