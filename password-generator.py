#!/usr/bin/env python3

import argparse
import secrets
import string
import sys


def error(message: str) -> None:
    RED = '\033[91m'
    RESET = '\033[0m'
    print(f'[{RED}!{RESET}] Error: {message}', file=sys.stderr)


def validate_symbols(symbols: str) -> None:
    if not symbols:
        raise ValueError("Symbols cannot be empty.")

    if not all(char in string.punctuation for char in symbols):
        raise ValueError("Only ASCII punctuation characters are allowed.")

    if len(symbols) != len(set(symbols)):
        raise ValueError("Duplicate symbols are not allowed.")


def gen_pass(length: int, symbols: str) -> str:
    chars = string.ascii_letters + string.digits + symbols
    return ''.join(secrets.choice(chars) for _ in range(length))


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Generate secure random passwords from the command line.',
        epilog=f"""Examples:
        python {sys.argv[0]} --length 16
        python {sys.argv[0]} --length 20 --count 5
        python {sys.argv[0]} --symbols \"$#%&\"""",
        formatter_class=argparse.RawDescriptionHelpFormatter
        )

    parser.add_argument('-l', '--length', help='Length of the password (default: 12, range: 1-128).', type=int, default=12)
    parser.add_argument('-c', '--count', help='Number of passwords to generate (default: 1, range: 1-100).', type=int, default=1)
    parser.add_argument('-s', '--symbols', help='Specify custom ASCII symbols to include in generated passwords (default: "!@#$%%&").', default='!@#$%&')
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    if not 1 <= args.length <= 128:
        error('The password length must be between 1 and 128 characters.')
        sys.exit(1)

    if not 1 <= args.count <= 100:
        error('The number of passwords must be between 1 and 100.')
        sys.exit(1)

    try:
        validate_symbols(args.symbols)
    except ValueError as e:
        error(str(e))
        sys.exit(1)

    for _ in range(args.count):
        password = gen_pass(args.length, args.symbols)
        print(password)


if __name__ == '__main__':
    main()