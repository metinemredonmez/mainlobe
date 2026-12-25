# agents

An agent interface for open-source EM tools, with checks that catch wrong results and a benchmark for agents that drive simulators.

**Status: planned.** No code yet.

## What it will do

- Expose open-source EM and RF libraries to AI agents through the Model Context Protocol (MCP), so an agent can set up a problem, run it and read the result.
- Ship known-answer cases with each tool: problems with an analytical or published solution that the agent's output is compared against.
- Provide a small, open benchmark so different agents and models can be compared on the same EM tasks.

## First milestone

An MCP server for [scikit-rf](https://github.com/scikit-rf/scikit-rf) (RF network analysis), with a set of known-answer checks that run in CI.

## Later candidates

openEMS (FDTD solver), Sionna RT (ray tracing) and RadarSimPy (radar simulation). Licenses differ between these projects, and some are GPL-3.0, so each one is checked before it is wrapped.

## Principles

- A result the agent cannot verify is reported as unverified, not as an answer.
- Wrappers stay thin. The solvers remain the source of truth.
