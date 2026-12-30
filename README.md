# 13 · Trace clinic

Locate a bottleneck with telemetry. **Passed.** [Demo and acceptance output](EVIDENCE.md)

[Implementation](demo.py) · [Acceptance source](test_demo.py) · [Portfolio](https://ceyit-amine.github.io/Portfolio/#portfolio)

## Architecture

~~~mermaid
flowchart LR
    N0["Request"] --> N1["Child spans"] --> N2["Histogram"] --> N3["Diagnosis"]
~~~

## Installation and usage

Use Python 3.12 or 3.13 with venv and pip. Review requirements.txt and resolved wheels before installation. Use a separate virtual environment in this directory. Python 3.14 compatibility is unverified. Run commands from this folder. 

### Windows PowerShell

~~~powershell
# Prepare once
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt

# Demo
.\.venv\Scripts\python.exe demo.py

# Acceptance
.\.venv\Scripts\python.exe -m unittest -v
~~~

### Linux / WSL

~~~bash
# Prepare once
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt

# Demo
.venv/bin/python demo.py

# Acceptance
.venv/bin/python -m unittest -v
~~~


## Lab exercise

Compare child span durations with histogram sums. Move the injected delay from shipping to tax and revisit the diagnosis.

**Acceptance goal** — identify highest duration and metric samples. The execution record contains the commands, terminal output and exit codes.

## What I learned

A span explains one trace while a histogram aggregates measurements. Matching operation names lets both views identify the same bottleneck.

## Security and limitations

Exporters stay in memory. Timings depend on host scheduling. The fixture models waiting with sleep and uses no external collector.

## Attribution

[open-telemetry/opentelemetry-demo](https://github.com/open-telemetry/opentelemetry-demo#readme) is the learning reference. This is an independent exercise with original source and fixtures. Upstream content remains under its own terms. See the [implementation reference](https://opentelemetry.io/docs/languages/python/instrumentation/).

## Optional isolated alternative

If the native toolchain is unavailable, use a local Linux Docker engine after reviewing the build inputs. Each run uses fresh storage.

~~~sh
docker build -t ep25-13 .
docker run --rm --network none ep25-13
docker run --rm --network none ep25-13 python -m unittest -v
~~~

## Verified Docker commands

Run in this directory using Linux containers. Runtime networking is disabled. The image tag is specific to this test run. Build it before using the homepage command.

~~~sh
docker build -t ep25-check-13:local .
docker run --rm --network none --memory 1g --cpus 2 ep25-check-13:local
docker run --rm --network none --memory 1g --cpus 2 ep25-check-13:local python -m unittest -v
~~~
