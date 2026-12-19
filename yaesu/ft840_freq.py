#!/usr/bin/env python3
"""Set the frequency of a Yaesu FT-840 via the CAT interface.

FT-840 CAT: 4800 baud, 8 data bits, no parity, 2 stop bits.
Every command is 5 bytes: P1 P2 P3 P4 OPCODE.
Opcode 0x0A = set frequency (0x01 is the FT-817 opcode); P1..P4 = 8 BCD digits (10 Hz),
bytes are sent least-significant first, e.g. 14.25000 MHz -> 00 50 42 01 0A.

Usage:
    python ft840_freq.py --port /dev/ttyUSB0 14.250      # MHz
    python ft840_freq.py --port /dev/ttyUSB0 7074000 --hz --mode USB
Requires: pip install pyserial
"""
import argparse
import sys
import time

import serial


def freq_to_cat(freq_hz: int) -> bytes:
    """Build the 5-byte CAT 'set frequency' command."""
    if not 100_000 <= freq_hz <= 30_000_000:
        raise ValueError("frequency out of range (0.1 - 30 MHz)")
    digits = f"{freq_hz // 10:08d}"  # 10 Hz units, 8 BCD digits
    data = bytes(int(digits[i:i + 2], 16) for i in range(6, -1, -2))  # least significant byte first
    return data + b"\x0a"


MODES = {"LSB": 0x00, "USB": 0x01, "CW": 0x02, "CWN": 0x03,
         "AM": 0x04, "AMN": 0x05, "FM": 0x06}
MODE_OPCODE = 0x0C  # FT-840 "set mode" (0x07 is the FT-817 opcode)


def main():
    ap = argparse.ArgumentParser(description="Set FT-840 frequency via CAT")
    ap.add_argument("frequency", type=float, help="frequency in MHz (or Hz with --hz)")
    ap.add_argument("--port", default="/dev/ttyUSB0", help="serial port")
    ap.add_argument("--baud", type=int, default=4800, help="baud rate (default 4800)")
    ap.add_argument("--mode", choices=sorted(MODES, key=MODES.get), help="also set mode (sent first)")
    ap.add_argument("--opcode", type=lambda x: int(x, 0), default=MODE_OPCODE,
                    help="mode opcode, default 0x0C")
    ap.add_argument("--hz", action="store_true", help="frequency is given in Hz")
    args = ap.parse_args()

    freq_hz = round(args.frequency if args.hz else args.frequency * 1e6)
    try:
        cmd = freq_to_cat(freq_hz)
    except ValueError as e:
        sys.exit(f"Error: {e}")

    with serial.Serial(args.port, args.baud, bytesize=8, parity=serial.PARITY_NONE,
                       stopbits=serial.STOPBITS_TWO, timeout=1) as ser:
        ser.reset_input_buffer()
        if args.mode:
            ser.write(bytes([0, 0, 0, MODES[args.mode], args.opcode]))
            ser.flush()
            time.sleep(0.1)
        ser.write(cmd)
        ser.flush()
        time.sleep(0.1)
    print(f"Sent {cmd.hex(' ')} -> {freq_hz / 1e6:.5f} MHz")


if __name__ == "__main__":
    main()
