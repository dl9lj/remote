/*
 stationusb.ino
 This sketch receives command characters over the USB-B serial port
 (hardware UART, 9600 baud) switches Power and PTT on and off.
 Originally a UDP version (based on Arduino public domain Example
 UDPSendReceive.pde from Michael Margodis); see station.ino.lan.bak
 
 compiled with Arduino 2.3.10 running on 
 ubuntu 22.04 LTS (64Bit)

 created 24 Oct 2026
 by Andreas Rix (DL9LJ)

 */

#include <SoftwareSerial.h>

int pwrPin = 2;
int pttPin = 4;
int ledPin = 13;


const long hostBaud = 9600;   // USB-B serial to PC

void setup() {
  pinMode(pwrPin, OUTPUT);
  pinMode(pttPin, OUTPUT);  
  pinMode(ledPin, OUTPUT);  
  digitalWrite(pwrPin, LOW);
  digitalWrite(pttPin, LOW); 
  digitalWrite(ledPin, LOW);  
  Serial.begin(hostBaud);
}

void loop() {

  int band;

  if(Serial.available())
  {
    int c = Serial.read();
    if (c == '\r' || c == '\n')   // ignore line terminators
      return;
    band = c;

    switch (band) {
 
    case 0x70:  // p Power Off
      digitalWrite(pwrPin, LOW);
      break;
    case 0x6F:  // o Power On
      digitalWrite(pwrPin, HIGH);
      break;
    case 0x78:  // x PTT Off
      digitalWrite(pttPin, LOW);
      digitalWrite(ledPin, LOW);
      break;
    case 0x79:  // y PTT On
      digitalWrite(pttPin, HIGH);
      digitalWrite(ledPin, HIGH);
      break;
 
     default:
      break;
  }

 }
  delay(10);
}
