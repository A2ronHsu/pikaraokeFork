"""Console-script entry point.

Dispatches subcommands before importing pikaraoke.app, which parses CLI args and
sets up gevent and Flask at module load - too early for an in-server front door.
"""

import os
import sys


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "set-admin-password":
        from pikaraoke.lib.set_admin_password import set_admin_password_command

        sys.exit(set_admin_password_command(sys.argv[2:]))

    from pikaraoke.app import main as run_server

    run_server()


def gui_main() -> None:
    """Windowless entry point for Windows desktop shortcuts (no console window)."""
    if sys.stdout is None or sys.stderr is None:
        log_stream = None
        try:
            from pikaraoke.lib.get_platform import get_data_directory

            log_path = os.path.join(get_data_directory(), "pikaraoke.log")
            log_stream = open(log_path, "a", encoding="utf-8", buffering=1)
        except OSError:
            log_stream = open(os.devnull, "w", encoding="utf-8")
        if sys.stdout is None:
            sys.stdout = log_stream
        if sys.stderr is None:
            sys.stderr = log_stream

    main()
