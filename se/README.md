# se

A requirements and verification workspace based on the NASA Systems Engineering Handbook.

**Status: early.** The first tool is [`trace`](trace/), a requirement-to-test traceability check. The rest is planned.

## What it will do

- Keep requirements as plain text files under version control, each with an owner, a rationale and a verification method (test, analysis, inspection or demonstration).
- Check traceability automatically: every requirement traces to a parent and to a verification activity, and gaps fail the build.
- Generate the working documents the handbook describes, such as the verification matrix and the compliance matrix, from the same source files.
- Offer an AI assistant that reviews requirement wording against the handbook's checklist and points to the section it relied on.

## First milestone

A command-line tool that validates a requirements set and produces a verification matrix, tried on one public example system.

## Source material

The process model follows NASA/SP-2016-6105 Rev2: life-cycle phases, key decision points and the 17 common technical processes. Review entrance and success criteria are defined in NPR 7123.1, not in the handbook, and will be added from there.

## Principles

- The assistant suggests; a person approves. No requirement is created or changed without review.
- Aims to run fully offline, so documents do not have to leave the machine.
