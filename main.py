"""
Cofy API - application entrypoint.

This file builds the CofyAPI app from the declarative settings.yaml, so the
whole instance - auth, integrations, modules - is configured in one file.
See https://github.com/EnergieID/cofy-api for all available modules & options.

Quick start:
  1. Copy .env.example → .env and fill in your values
  2. `uv sync` to install dependencies
  3. `poe dev` to start the dev server (auto-reloads, reads .env)
"""

from os import environ
from pathlib import Path

import yaml
from cofy.api import CofyAPI
from cofy.modules.discovery import discover_all_types

# Register every installed module, source and format type, so settings.yaml can use any of them.
discover_all_types()

SETTINGS_PATH = Path(__file__).resolve().parent / "settings.yaml"

settings = yaml.safe_load(SETTINGS_PATH.read_text())

# The API token stays out of settings.yaml and comes from the environment instead.
settings["auth"]["tokens"][0]["key"] = environ["ENERGY_ID_COFY_API_TOKEN"]

cofy = CofyAPI.create(settings)

app = cofy
