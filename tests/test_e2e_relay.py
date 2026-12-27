import subprocess, sys
from pathlib import Path

if __name__ == '__main__':
    srv = Path(__file__).resolve().parents[1] / 'src' / 'aegis_relay_server.py'
    sys.exit(subprocess.call([sys.executable, str(srv), '--self-test-only']))
