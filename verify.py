from pathlib import Path
import csv, hashlib, subprocess, sys
import numpy as np
root=Path(__file__).resolve().parent
src=root
def read(name):
    return np.loadtxt(src/name,delimiter=',',skiprows=1)
def check_wake():
    rows=list(csv.DictReader((src/'frames.csv').open()))
    assert len(rows)==32
    for row in rows:
        assert hashlib.sha256((root/'assets'/row['filename']).read_bytes()).hexdigest()==row['sha256']
    print('Wake frame checksums matched')

if __name__=='__main__':
    check_wake()
