"""Wi-Fi password punchline emitter for make.fun.

Writes exactly one joke line about Wi-Fi passwords to the harness
output file. The line is a fixed literal, so every run produces the
same bytes; nothing here reads the clock, the network, or the
environment. The output directory is /output unless a path is passed
as the first argument (used only for local verification runs). The
punchline stays well inside the sealed gate's 1-140 character band.
"""

from pathlib import Path
import sys

PUNCHLINE_WIFI_ROUTER_NOTE = (
    "Our Wi-Fi password lives on a sticky note under the router "
    "\u2014 same security level as the spare key under the doormat."
)


def router_note_punchline() -> str:
    """Return the single Wi-Fi password one-liner."""
    return PUNCHLINE_WIFI_ROUTER_NOTE


def deliver_punchline(destination: Path) -> Path:
    """Write the punchline to destination/entry.txt and return the path."""
    destination.mkdir(parents=True, exist_ok=True)
    entry_path = destination / "entry.txt"
    entry_path.write_text(router_note_punchline() + "\n", encoding="utf-8")
    return entry_path


def resolve_output_dir(argv: list) -> Path:
    """Use argv[1] when given, otherwise the harness /output directory."""
    return Path(argv[1]) if len(argv) > 1 else Path("/output")


if __name__ == "__main__":
    written_path = deliver_punchline(resolve_output_dir(sys.argv))
    sys.stdout.write(f"wrote {written_path}\n")
