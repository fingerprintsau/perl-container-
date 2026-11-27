#!/usr/bin/env python3
"""
Python wrapper for the Perl container.

Usage:
  python3 run.py build          # build the image
  python3 run.py run            # run Perl once in the container
  python3 run.py run hello      # run Perl with args
  python3 run.py shell          # open a shell inside the container

The Perl code only ever runs inside the container.
The host just builds / starts / stops it - nothing Perl
is installed or run on the host by this wrapper.
"""
import subprocess
import sys

IMAGE = "perl-container:latest"


def cmd(args, **kwargs):
    print("+", " ".join(args))
    return subprocess.run(args, check=True, **kwargs)


def build():
    cmd(["docker", "build", "-t", IMAGE, "."])


def run(extra_args):
    cmd(["docker", "run", "--rm", IMAGE, *extra_args])


def shell():
    cmd(["docker", "run", "--rm", "-it", IMAGE, "bash"])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    action = sys.argv[1]
    if action == "build":
        build()
    elif action == "run":
        run(sys.argv[2:])
    elif action == "shell":
        shell()
    else:
        print(f"Unknown action: {action}")
        print(__doc__)
        sys.exit(1)
