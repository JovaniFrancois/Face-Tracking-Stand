#!/usr/bin/env python3
"""Launcher for the face-tracking stand. Run from the project root, same as run.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from tracker import main

if __name__ == "__main__":
    main()
