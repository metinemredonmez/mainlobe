# sar

Natural-language questions over open synthetic aperture radar (SAR) archives, answered by running real processing jobs.

**Status: planned.** No code yet.

## What it will do

- Take a question such as "what flooded near this river in the week after this date?" and turn it into a search, a processing job and a map.
- Use openly available data (Sentinel-1, NISAR) and on-demand processing services instead of heavy local compute.
- Return the map together with the scenes, parameters and method used, so the answer can be checked and repeated.

## First milestone

Reproduce a published flood-extent map for one well-documented past event, end to end from a text question, and report how closely the result matches.

## Principles

- The language model plans and calls tools. It does not interpret radar images by eye.
- Every answer lists its inputs. An answer that cannot be traced to scenes and parameters is not returned.
- Dataset and model licenses are checked before use.
