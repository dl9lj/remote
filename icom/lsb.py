#!/usr/bin/env python3
"""Send an ICOM CI-V command via /dev/ttyUSB0 (1200 baud, 8N1)."""
""" 00 LSB, 01 USB, 02 AM, 03 CW, 04 RTTY, 05 FM."""

import serial

PORT = "/dev/ttyUSB0"
icom = bytes([0xFE, 0xFE, 0x04,0xE0, 0x06, 0x00, 0xFD ])

with serial.Serial(PORT, baudrate=1200, bytesize=serial.EIGHTBITS,
                   parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE,
                   timeout=1) as ser:
    ser.write(icom)
    ser.flush()
    print("sent:", icom.hex(" ").upper())
