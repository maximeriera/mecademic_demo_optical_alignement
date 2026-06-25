# Mecademic Demo Template

This directory contains template configurations and task scripts for the Mecademic Demo Application.

## Contents

- **`config.yaml`**: The main configuration file for the application, where devices and overall settings are defined.
- **`production_context.yaml`**: Context variables, state parameters, and definitions used during production runs.
- **Task Scripts** (`calib.py`, `home.py`, `prod.py`, `shipment.py`): Python scripts defining specific routines and routines to be executed by the Application Controller.
- **`manual_actions.py`**: Registry of project-specific manual runtime subroutines that appear in the Manual tab (for example inspect-only, line-scan only).

## Usage

Use this directory as a template or reference when creating your own workspace configurations for the Mecademic application. When launching the app, you can specify your workspace directory using the `--workspace` flag.

Manual runtime actions are configured in `config.yaml` under `manual_actions`, and each configured `key` must exist in `manual_actions.py`.
The same functions are meant to be reused inside `prod.py` (or other routines) by importing them from `manual_actions.py`, so you keep one implementation for both manual testing and production flow.

For example:
```bash
python app.py --workspace ./mecademic_demo_template/
```
