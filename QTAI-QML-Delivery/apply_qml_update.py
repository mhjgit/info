#!/usr/bin/env python3
"""Copy this reviewed course into the correct QTAI checkout; never commit or push."""
from pathlib import Path, PurePosixPath
import argparse
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], text=True).strip()


def fail(message):
    raise SystemExit('Stopped without copying files: ' + message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository', help='Root of your mhjensen/QTAI checkout')
    parser.add_argument('--check', action='store_true', help='Validate without writing')
    args = parser.parse_args()
    root = Path(args.repository).expanduser().resolve()
    try:
        if Path(git(root, 'rev-parse', '--show-toplevel')).resolve() != root:
            fail('Give the repository root, not a subfolder.')
        remote = git(root, 'remote', 'get-url', 'origin')
    except (subprocess.CalledProcessError, FileNotFoundError):
        fail('The target must be an existing Git checkout.')
    if remote not in {
        'https://github.com/mhjensen/QTAI.git', 'https://github.com/mhjensen/QTAI',
        'git@github.com:mhjensen/QTAI.git', 'ssh://git@github.com/mhjensen/QTAI.git'
    }:
        fail('The origin is not mhjensen/QTAI: ' + remote)
    manifest = json.loads((HERE / 'manifest.json').read_text())
    pending = []
    # Validate every file before making any change, including path and edit checks.
    for entry in manifest['files']:
        rel = PurePosixPath(entry['path'])
        if rel.is_absolute() or '..' in rel.parts or '.git' in rel.parts:
            fail('Invalid payload path: ' + str(rel))
        source, target = HERE / 'UPLOAD' / rel, root / rel
        if source.is_symlink() or not source.is_file() or digest(source) != entry['after_sha256']:
            fail('Payload file missing or changed: ' + str(rel))
        for candidate in [target, *target.parents]:
            if candidate == root:
                break
            if candidate.is_symlink():
                fail('Target path contains a symbolic link: ' + str(candidate))
        if not target.resolve().is_relative_to(root):
            fail('Target escapes repository: ' + str(rel))
        if target.exists():
            if not target.is_file():
                fail('Target is not a regular file: ' + str(rel))
            current = digest(target)
            if current == entry['after_sha256']:
                continue
            if current != entry['before_sha256']:
                fail('Existing file differs from the reviewed base: ' + str(rel) +
                     '. Keep your changes and merge this file manually.')
        elif entry['before_sha256'] is not None:
            fail('An existing base file is missing: ' + str(rel))
        pending.append((rel, source, target))
    print('Verified repository:', root)
    print('Origin:', remote)
    print('Files requiring update:', len(pending))
    if args.check:
        print('Check only; nothing changed.')
        return
    if not pending:
        print('This course update is already installed.')
        return
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    backup = HERE / 'backups' / stamp
    for rel, source, target in pending:
        if target.exists():
            old = backup / rel
            old.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, old)
        target.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary = tempfile.mkstemp(prefix='.qtai-qml-', dir=target.parent)
        try:
            with os.fdopen(fd, 'wb') as stream:
                stream.write(source.read_bytes())
            os.chmod(temporary, 0o644)
            os.replace(temporary, target)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
    for entry in manifest['files']:
        assert digest(root / entry['path']) == entry['after_sha256']
    print('Installed and verified', len(pending), 'files.')
    if backup.exists():
        print('Previous versions saved in:', backup)
    result = subprocess.run([sys.executable, str(root / 'tools/verify_qml_course.py')], cwd=root)
    if result.returncode:
        raise SystemExit('Files copied, but a verification failed. Review the output before publishing.')
    print('No commit or push was made. Follow START_HERE.md to review and publish.')


if __name__ == '__main__':
    main()
