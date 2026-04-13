# Galaxy Tool Generator for _anvi'o_

This repository contains a Python utility that automates the generation of Galaxy tool wrappers (`.xml` files) for the _anvi'o_ framework.

By utilizing introspection and parsing existing `argparse` definitions within _anvi'o_ source scripts, this tool creates compliant Galaxy XML wrappers, enabling _anvi'o_ functionalities to be easily integrated into Galaxy instances.

## Features

- __Automatic Introspection__: instead of manually writing XML wrappers, the script patches the standard python `argparse` library to intercept argument definitions directly from _anvi'o_ source code.
- __Mapping__: automatically maps _anvi'o_ parameter types (files, databases, integers, floats) to their corresponding Galaxy input types using a customizable mapping system.
- __Interactive Tool Support__: detects and configures interactive _anvi'o_ tools, setting up the necessary container and port definitions for Galaxy interactive environments.
- __Junja2 Templating__: uses a Jinja2 template engine to produce clean and consistent XML output.

## Prerequisites

- Python 3
- _anvi'o_ source code (cloned locally)
- Jinja2 Python library

## Installation and Usage

To generate the tools, you need the _anvi'o_ source code present locally, as the generator script scans the directory structure (specifically `bin` and `sandbox relative to its execution path).

### Set up the Environment

Create a conda environment containing _anvi'o_ and the necessary dependencies.

```bash
conda create -n anvio-galaxy anvio jinja2 -y
conda activate anvio-galaxy
```

### Prepare the Directory Structure

You need a specific directory structure for the script to locate the _anvi'o_ binaries correctly.

1. Clone the _anvi'o_ repository.
2. Create a `galaxy` folder inside the _anvi'o_ repository.
3. Clone __this__ repository into that galaxy folder.

```bash
# Clone anvi'o and enter the directory
git clone https://github.com/merenlab/anvio.git
cd anvio

# Clone this generator repository
git clone https://github.com/BlankenbergLab/tool-generator-anvio.git

# Rename and enter the cloned repository
mv tool-generator-anvio galaxy
cd galaxy
```

### Install the Generator

Install this repository as an editable Python package from the repository root.

```bash
python -m pip install -e .
```

For local development and tests, install the test extra.

```bash
python -m pip install -e ".[test]"
```

### Run the Generator

Execute the script. It will scan the parent directories (`../bin` and `../sandbox`) for Python scripts, parse their arguments, and generate the Galaxy XML wrappers.

```bash
tool-generator-anvio
```

The legacy script entry point is still available:

```bash
python tool-generator-anvio.py
```

### Output

The script creates an `output` directory containing:

- `.xml` files: individual Galaxy tool wrappers for every supported _anvi'o_ script found.
- `.shed.yml` file: a Tool Shed configuration file.
- `scripts` folder: auxiliary scripts if generated

## How it Works

The core logic relies on the `FakeArg` class. When the generator reads an _anvi'o_ script:

1. It temporarily replaces `argparse.ArgumentParser` with `FakeArg`.
2. It executes the parsing block of the target script.
3. Instead of parsing command line arguments, `FakeArg` records the defined arguments, flags, types, and help text.
4. These recorded parameters are matched against `src/tool_generator_anvio/configs.py` and `src/tool_generator_anvio/parameters.py` to determine the correct Galaxy XML representation (e.g. `<param type="data" format="fasta" ... />`).
5. The final XML is rendered using `src/tool_generator_anvio/templates.py`.

## Configuration

If you need to modify how tools are generated, you can edit the following files:

- `src/tool_generator_anvio/configs.py`: defines versions, containers, tools to skip, and interactive port settings.
- `src/tool_generator_anvio/parameters.py`: controls the mapping between `argparse` input types (via `metavar`) and Galaxy tool inputs. If a specific argument is being auto-detected incorrectly (e.g., a file path showing up as a text string), you can add a manual override here.

## Development

Run the test suite with pytest.

```bash
pytest
```

GitHub Actions CI installs the package and runs pytest on Python 3.9 through 3.13. The workflow sets `FORCE_JAVASCRIPT_ACTIONS_TO_NODE24=true` so JavaScript actions run under Node.js 24 on compatible GitHub runners.

## License

This tool is released as open source under the terms of the [MIT License](LICENSE)

## Bug reporting and feature requests

Please submit bug reports and feature requests to the [issue tracker](https://github.com/BlankenbergLab/tool-generator-anvio/issues) on GitHub.
