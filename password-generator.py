#!/usr/bin/env python3

import argparse
import secrets
import string
import sys


def error(message: str) -> None:
    RED = '\033[91m'
    RESET = '\033[0m'
    print(f'[{RED}!{RESET}] Error: {message}', file=sys.stderr)


def gen_pass(length: int) -> str:
    chars = string.ascii_letters + string.digits + '!@#$%&'

    password = []
    for _ in range(length):
        password.append(secrets.choice(chars))
    return ''.join(password)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Generate secure random passwords from the command line.',
        epilog=f"Example: python {sys.argv[0]} --length 20",
        formatter_class=argparse.RawDescriptionHelpFormatter
        )

    parser.add_argument('-l', '--length', help='Length of the password (default: 12, range: 1-128).', type=int, default=12)
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    if not 1 <= args.length <= 128:
        error('The password length must be between 1 and 128 characters.')
        sys.exit(1)

    password = gen_pass(args.length)

    print(password)


if __name__ == '__main__':
    main()