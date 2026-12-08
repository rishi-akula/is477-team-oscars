"""Reproduce acquisition through visualization in a separate output directory."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def call(script, *args):
    subprocess.run([sys.executable, str(ROOT / script), *map(str, args)], check=True, cwd=ROOT)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, default=ROOT / 'reproduced')
    args = parser.parse_args()
    workspace = args.workspace.resolve()
    if workspace.exists() and any(workspace.iterdir()):
        parser.error('Choose an absent or empty --workspace to avoid stale results')
    raw = workspace / 'data' / 'raw'
    raw.mkdir(parents=True, exist_ok=True)
    for name in ('ACSST5Y2023.S1501-Data.csv', 'ACSST5Y2023.S1901-Data.csv'):
        shutil.copyfile(ROOT / 'data' / 'raw' / name, raw / name)
    call('scripts/acquire.py', '--root', workspace, '--sources', 'cdc', 'bls')
    call('scripts/stage_acs.py', '--root', workspace)
    output = workspace / 'outputs'
    call('run_processing.py', '--input', workspace / 'data' / 'staged', '--output', output)
    call('scripts/Visualization.py', '--output-dir', output)
    print('Reproduction complete:', output)

if __name__ == '__main__':
    main()
