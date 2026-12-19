#!/usr/bin/env python3
"""Read single keypresses and send each character to /dev/ttyACM0 at 9600 baud.

Press Ctrl+C to quit.
"""

import sys
import termios
import tty

import serial

PORT = "/dev/ttyACM0"
BAUD = 9600


def main():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)

    with serial.Serial(PORT, BAUD, timeout=1) as ser:
        print(f"Sending keypresses to {PORT} @ {BAUD} baud. Ctrl+C to quit.")
        try:
            # cbreak: keys are delivered immediately without Enter, Ctrl+C still works
            tty.setcbreak(fd)
            while True:
                ch = sys.stdin.read(1)
                ser.write(ch.encode("utf-8"))
                ser.flush()
                print(f"sent {ch!r} (0x{ord(ch):02X})", end="\r\n", flush=True)
        except KeyboardInterrupt:
            pass
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


if __name__ == "__main__":
    main()
