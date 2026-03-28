#!/usr/bin/env python3
"""crc16 - CRC-16 checksum calculator."""
import argparse, sys

def crc16(data: bytes, poly: int = 0xA001, init: int = 0xFFFF) -> int:
    crc = init
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1: crc = (crc >> 1) ^ poly
            else: crc >>= 1
    return crc & 0xFFFF

def main():
    p = argparse.ArgumentParser(description="CRC-16 checksum")
    p.add_argument("input", nargs="?", help="File or - for stdin")
    p.add_argument("-s", "--string", help="Calculate from string")
    p.add_argument("-p", "--poly", default="0xA001", help="Polynomial")
    args = p.parse_args()
    poly = int(args.poly, 16)
    if args.string:
        data = args.string.encode()
    elif args.input and args.input != "-":
        data = open(args.input, "rb").read()
    else:
        data = sys.stdin.buffer.read()
    result = crc16(data, poly)
    print(f"0x{result:04X}")

if __name__ == "__main__":
    main()
