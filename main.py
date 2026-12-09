#!/usr/bin/env python3
"""The Funniest Lazy One-Liner entry.

Writes the chosen one-liner to entry.txt inside the output directory.
Deterministic, stdlib only, no network.
"""

import argparse
import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "I hired a TaskRabbit to build my standing desk, "
    "then tipped her twenty bucks to just stand at it for me."
)


from dataclasses import dataclass


@dataclass(frozen=True)
class EntryConfig:
    """Resolved runtime configuration for the entry writer."""
    output_dir: Path
    text: str


def build_entry_text():
    """Assemble the one-liner from its two beats (setup + twist)."""
    setup = "I hired a TaskRabbit to build my standing desk, "
    twist = "then tipped her twenty bucks to just stand at it for me."
    return setup + twist


def load_config(cli_value):
    """Resolve CLI flag / env var / default into an EntryConfig."""
    if cli_value:
        output_dir = Path(cli_value)
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    else:
        output_dir = Path("/output")
    return EntryConfig(output_dir=output_dir, text=build_entry_text())


def resolve_output_dir(cli_value):
    """Backwards-compatible helper: return just the output directory."""
    return load_config(cli_value).output_dir


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the lazy one-liner entry.")
    parser.add_argument("--output-dir", default=None,
                        help="Directory to write entry.txt into")
    args = parser.parse_args(argv)

    config = load_config(args.output_dir)
    config.output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = config.output_dir / "entry.txt"
    entry_path.write_text(config.text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
