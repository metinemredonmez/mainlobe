# mainlobe

Open software for electromagnetic sensing systems (radar, RF and synthetic aperture radar) and for the engineering process used to build and test them.

> **Status: early stage.** Research and scoping are in progress. The first small tool is [`se/trace`](se/trace/); everything else below is planned and the list may still change.

## Why

Good tools for electromagnetic (EM) systems exist, but most are costly desktop suites or libraries that assume years of background. mainlobe aims at the space in between: tools that run in a browser or from a command line, explain what they compute, and can be driven by AI agents as well as by people.

## Tracks

mainlobe is an umbrella for several small projects that live in this one repository. Each track has its own folder and README.

| Track | Idea | Status |
|---|---|---|
| [`lab`](lab/) | Interactive radar and EM calculators and simulations in the browser, with an AI tutor that explains each result | Planned |
| [`agents`](agents/) | An agent interface (MCP) for open-source EM solvers, with checks that catch wrong results, and a benchmark for such agents | Planned |
| [`sar`](sar/) | Natural-language questions over open SAR archives such as Sentinel-1 and NISAR, answered by running real processing jobs | Planned |
| [`se`](se/) | A requirements and verification workspace based on the NASA Systems Engineering Handbook | First tool: [`se/trace`](se/trace/) |

## Getting started

```bash
gh repo clone metinemredonmez/mainlobe
cd mainlobe
```

There is nothing to build yet, and no environment variables or secrets are needed. The only runnable code so far is the requirement traceability check in [`se/trace`](se/trace/). It needs Python 3 and PyYAML:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r se/trace/requirements.txt
cd se/trace && python -m unittest test_reqtrace -v
```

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

Released under the [MIT License](LICENSE).
