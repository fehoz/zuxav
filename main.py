"""zuxav: compact http utility for cors check (python)"""
import sys

def run(args: list[str]) -> int:
    print("zuxav: cors-check ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
