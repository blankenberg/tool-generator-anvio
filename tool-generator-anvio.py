#!/usr/bin/env python3
"""Compatibility wrapper for the tool-generator-anvio command."""

import os
import sys


sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from tool_generator_anvio.generator import main


if __name__ == "__main__":
    main()
