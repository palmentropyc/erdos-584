#!/bin/sh
# Runs the tests of the finite steps of PROOF.md (Python 3, no packages, under a minute).
cd "$(dirname "$0")" || exit 1
perl -e 'alarm 1200; exec @ARGV' python3 -O code/check.py || { echo "FAILED"; exit 1; }
