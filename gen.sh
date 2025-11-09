#!/usr/bin/env bash
set -e
echo "== strongpassgen termux installer =="
if ! command -v python3 >/dev/null 2>&1; then
  echo "[*] python3 not found. Installing..."
  pkg update -y
  pkg install -y python
fi
python3 -m pip install --upgrade pip setuptools wheel
if [ -f "setup.py" ] || [ -f "pyproject.toml" ]; then
  echo "[*] Installing package (editable)..."
  python3 -m pip install -e .
else
  echo "[!] setup.py not found. Using module run."
fi
echo "[*] Done. Example:"
echo "  strong-pass-gen random -L 16"
if command -v strong-pass-gen >/dev/null 2>&1; then
  strong-pass-gen --help || true
else
  python3 -m strong_pass_gen.cli --help || true
fi
echo "Installer finished."
