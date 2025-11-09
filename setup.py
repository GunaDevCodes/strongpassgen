# setup.py
from setuptools import setup, find_packages

setup(
    name="strong-pass-gen",
    version="0.1.0",
    description="CLI password & passphrase generator (bundled wordlist)",
    packages=find_packages(),
    include_package_data=True,
    package_data={"strong_pass_gen": ["data/wordlist.txt"]},
    entry_points={
        "console_scripts": [
            "strong-pass-gen=strong_pass_gen.cli:main",
        ],
    },
    install_requires=[],
    python_requires=">=3.7",
)
