# strong_pass_gen/cli.py
import argparse
from . import generator

def main():
    p = argparse.ArgumentParser(prog="strong-pass-gen")
    sub = p.add_subparsers(dest="mode")

    pr = sub.add_parser("random")
    pr.add_argument("-L","--length", type=int, default=16)
    pr.add_argument("--no-upper", action="store_true")
    pr.add_argument("--no-lower", action="store_true")
    pr.add_argument("--no-digits", action="store_true")
    pr.add_argument("--no-symbols", action="store_true")

    pp = sub.add_parser("phrase")
    pp.add_argument("-w","--words", type=int, default=4)
    pp.add_argument("-s","--sep", default='-')

    args = p.parse_args()

    if args.mode == "phrase":
        print(generator.generate_passphrase(num_words=args.words, separator=args.sep))
    else:
        print(generator.generate_password(
            length=getattr(args, "length", 16),
            upper=not getattr(args, "no_upper", False),
            lower=not getattr(args, "no_lower", False),
            digits=not getattr(args, "no_digits", False),
            symbols=not getattr(args, "no_symbols", False),
        ))

if __name__ == "__main__":
    main()
