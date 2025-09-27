# Asyncio from scratch (refactored)

Primary components of asyncio:
 * Event loop
 * Coroutines
 * Tasks - manage the execution of coroutines and are responsible for their scheduling
 * Futures - special placeholders for results of tasks, which may not have been completed yet
 * Transports And Protocols

This repository was refactored into a standard Python package layout.

Package layout:
- asyncio_scratch/
  - __init__.py     (package entry)
  - core.py         (original implementation moved here)
- tests/
  - test_basic.py   (simple import test)
- pyproject.toml    (basic packaging metadata)

The original README was backed up to README.md.bak (if it existed).
