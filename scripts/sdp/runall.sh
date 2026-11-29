#!/bin/bash
# author avaava791: one (n, e, seed) per call. Usage: ./runall.sh 300 600 ...  (set PYTHON to a Python with numpy, scipy, cvxpy)
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
for n in "$@"; do for e in 0.3 0.4; do for sd in 1 2; do
  $PY sdp.py $n $e $sd r${n}_${e}_${sd}.json > /dev/null || echo FAIL $n $e $sd
  echo done $n $e $sd
done; done; done
