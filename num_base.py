import argparse, string

DIGITS = string.digits + string.ascii_lowercase

def to_base(n, base):
    if n == 0: return "0"
    neg = n < 0
    n = abs(n)
    result = []
    while n:
        result.append(DIGITS[n % base])
        n //= base
    if neg: result.append("-")
    return "".join(reversed(result))

def from_base(s, base):
    return int(s, base)

def main():
    p = argparse.ArgumentParser(description="Number base converter")
    p.add_argument("number")
    p.add_argument("-f", "--from-base", type=int, default=10)
    p.add_argument("-t", "--to-base", type=int, default=10)
    p.add_argument("--all", action="store_true", help="Show bin/oct/dec/hex")
    args = p.parse_args()
    n = from_base(args.number, args.from_base)
    if args.all:
        print(f"bin: {to_base(n, 2)}")
        print(f"oct: {to_base(n, 8)}")
        print(f"dec: {n}")
        print(f"hex: {to_base(n, 16)}")
    else:
        print(to_base(n, args.to_base))

if __name__ == "__main__":
    main()
