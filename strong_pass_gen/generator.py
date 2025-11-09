# strong_pass_gen/generator.py
import secrets
import string
from importlib import resources

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>/?"

def _load_builtin_wordlist():
    try:
        with resources.open_text("strong_pass_gen.data", "wordlist.txt", encoding="utf-8") as f:
            return [w.strip() for w in f.read().splitlines() if w.strip()]
    except Exception:
        return ["alpha","beta","gamma","delta","omega","kappa","sigma","theta","lambda","tau"]

def generate_password(length=16, upper=True, lower=True, digits=True, symbols=True):
    pools = ""
    if lower: pools += string.ascii_lowercase
    if upper: pools += string.ascii_uppercase
    if digits: pools += string.digits
    if symbols: pools += SYMBOLS
    if not pools:
        raise ValueError("No character sets selected")
    return ''.join(secrets.choice(pools) for _ in range(length))

def generate_passphrase(num_words=4, separator='-', wordlist=None):
    if wordlist is None:
        wordlist = _load_builtin_wordlist()
    return separator.join(secrets.choice(wordlist) for _ in range(num_words))
