import hashlib
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def apply():
    manifest = json.loads((ROOT / 'patches/concord-cn2.json').read_text())
    core = ROOT / 'concord'
    patch = ROOT / 'patches/concord-cn2.patch'
    if hashlib.sha256(patch.read_bytes()).hexdigest() != manifest['patch_sha256']:
        raise ValueError('Concord patch checksum does not match its manifest.')
    head = subprocess.check_output(['git', '-C', str(core), 'rev-parse', 'HEAD'], text=True).strip()
    if head != manifest['base_commit']:
        raise ValueError('Concord revision differs from the reviewed patch base; update the submodule first.')
    command = ['git', '-C', str(core), 'apply', '--whitespace=error']
    if subprocess.run(command + ['--reverse', '--check', str(patch)], capture_output=True).returncode == 0:
        print('Concord custom protocols are already applied.')
        return
    subprocess.run(command + ['--check', str(patch)], check=True)
    subprocess.run(command + [str(patch)], check=True)
    print('Applied native QyProxy, CMCC, UU SNI and VK S6 protocols to Concord.')


if __name__ == '__main__':
    apply()
