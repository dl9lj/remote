# remote
remote station for icom- or yaesu transceiver

simple remote station to connect a transmitter over the internet (**transmit only**).

only AC connection and a mobile phone (hotspot) is required at the remote location.

Remote1: Block diagram of LAN solution with audio server

![J1](pics/Remote1.png)

------------------------------------------------------------------------------------------------------
Remote2: Block diagram of a solution with WLAN Hotspot (e.g. mobile phone)

![J2](pics/Remote2.png)

------------------------------------------------------------------------------------------------------
Remote3: Block diagram of a solution for an old transceiver without Remote or CAT interface

![J3](pics/Remote3.png)

------------------------------------------------------------------------------------------------------
Remote4: Block diagram of a solution without audio server using a FM transceiver for audio transmission

![J4](pics/Remote4.png)

-------------------------------------------------------------------------------------------------------

#### Documentation

Simple setup with a remote PC

The remote PC is located at the remote site and is connected to the internet via LAN.
The directories icom and yaesu are copied to this PC (home directory).
The same directories are also on the control computer. This directory also
contains the script for transmitting the audio data (./mic.sh).
ssh and python3 are required on the computer. An ssh connection is established from the control computer,
after which the transceiver is controlled on the
remote computer. The control computer acts only as a terminal.

The yaesu directory contains key.py. With this script the power outlet
can be switched on and off (o/p). The PTT can also be operated with it (y/x).
sudo python3 key.py

In another terminal, the frequency and mode of the transceiver can be set with
sudo python3 ft840_freq.py --port /dev/ttyUSB0 3.690 --mode AM
In AM mode, pressing the PTT triggers the antenna tuner. After tuning, the mode can then be changed to LSB.
sudo python3 ft840_freq.py --port /dev/ttyUSB0 3.690 --mode LSB

Without an audio server, the audio can be transmitted to a receiver with a radio
(e.g. FM 430 MHz). In this case, all control takes place on the remote computer.
Audio test files located in the wav directory can also be played.
aplay -D plughw:1,0 weather.wav

A VPN connection is required for the LAN connection. When using a Fritz!Box,
WireGuard can be used from Fritz!OS 7.50. However, the connection does not work with
all providers. A working WireGuard connection could be set up, for example, with a Fritz!Box 7490 with
1&1. On the remote side, the remote PC can reach the control computer via a Vodafone hotspot.

#### Audio connection over LAN
An audio server can be started on the remote computer with ./serverb.sh. On the
control computer, an audio stream can be started with ./mic.sh, which can be received by the audio server
on the remote computer. The remote computer can be connected to the transceiver via a USB sound card.

#### Remote PC
In addition to the two directories icom and yaesu, some tools must be installed on the remote PC.  
sudo apt install gstreamer1.0-tools gstreamer1.0-plugins-base gstreamer1.0-plugins-good gstreamer1.0-plugins-bad gstreamer1.0-pulseaudio  
sudo ufw allow 5004/udp  
sudo apt install ffmpeg  
Test with ffmpeg -re -i song.mp3 -c:a libopus -b:a 128k -ar 48000 -payload_type 96 -f rtp rtp://<IP>:5004  

#### Control PC
The audio tools must also be installed on the control PC.  
sudo apt install gstreamer1.0-tools gstreamer1.0-plugins-base gstreamer1.0-plugins-good gstreamer1.0-plugins-bad gstreamer1.0-pulseaudio  
sudo ufw allow 5004/udp  
sudo apt install ffmpeg  
Test with ffmpeg -re -i song.mp3 -c:a libopus -b:a 128k -ar 48000 -payload_type 96 -f rtp rtp://<IP>:5004  

#### WireGuard VPN
The VPN can be enabled in the Fritz!Box. Fritz!Box 7490, Fritz!OS 7.62  
Internet - Permit Access - VPN (WireGuard) - Add Connection  
An account must be created so that the Fritz!Box can be found again on the internet.  
You get a configuration file that must be installed on the remote computer.  

sudo apt install wireguard   
sudo nmcli connection import type wireguard file wg_config.conf  

The connection can be started, stopped and deleted.  
sudo nmcli connection down "wg_config"  
sudo nmcli connection up "wg_config"  
nmcli connection delete "wg_config"  

sudo cp wg_config.conf /etc/wireguard/wg0.conf  
sudo chmod 600 /etc/wireguard/wg0.conf  


The remote computer is connected to the internet via a mobile phone hotspot and finds the
Fritz!Box. With ip a you can find the new IP address and ping the computers connected to the
Fritz!Box. The remote computer can now be reached via ssh from the control computer at the Fritz!Box.

#### ssh
If ssh was not installed, you can install it afterwards.  
sudo apt install openssh-server  
sudo systemctl status ssh  
sudo ufw allow ssh  
sudo ufw status  

#### python3
If python is not installed, it must also be installed afterwards.  
sudo apt install make gcc libgtk-3-dev libwebkitgtk-dev libgstreamer-gl1.0-0 freeglut3 freeglut3-dev  
pip install -U -f https://wxpython.org(lsb_release -rs) wxPython  
pip install -U -f wxPython  
sudo apt install wxpython  

pip install -U -f https://extras.wxpython.org/wxPython4/extras/linux/gtk3/ubuntu-22.04 wxPython  
pip install -U -f https://extras.wxpython.org/wxPython4/extras/linux/gtk3/ubuntu-24.04 wxPython  
sudo apt install python3-wxgtk4.0  

#### pyserial
pyserial is required for the USB serial interfaces.  
sudo apt install pyserial  
sudo apt install python3-serial  
To access the interfaces as a sudoer, the users must be added.  
sudo gtkterm  
sudo usermod -aG sudo test  

#### alsa audio
The remote computer is operated without a monitor. If you access the sound devices via ssh using alsamixer, the
USB sound card is not easy to find. The default is pipewire.
aplay -l gives you a list of the connected sound devices.  
alsamixer -c1 - shows card 1.  
By changing the value (0,1,2...) you can access the various sound devices.  
With aplay -D plughw:1,0 hallo.wav, audio files can be played on card 1.  


#### Arduino (Power and PTT)
int pwrPin = 2; // turn on, off power relay, ac power connector  
int pttPin = 4; // turn on, off ptt relay , 3.5mm receptacle  


#### Cable
Icom IC-735 ACC1 (2 GND, 3 PTT, 4 MOD, 5 AF) -> DSUB9 (6/7,5,1,3)  
Icom IC-735 Remote (TIP1 RXD, 3 GND) -> PIN (4,1)  
Yaesu FT-840 MIC (6 PTT, 7 GND, 8 MOD) -> DSUB9 (5,6,1)  
Yaesu FT-840 CAT (1 GND, 3 RXD) -> PIN (4,1)  
USB-UART(5V) PIN (4 TXD, 1 GND)  
USB-Audio -> 3.5mm Jack (1 Audio, 3 GND)  

#### Adapter
DSUB (1 MIC, 5 PTT, 6 GND, 7 MIC GND)  
Audio 3.5mm receptacle (1 Audio, 3 GND)  
PTT 3.5mm receptacle (1 PTT, 3 GND)  

#### Procedure
- establish vpn connection to the remote computer   
- open 4 terminals on control computer  
  
Terminal 1: start your local receiver (e.g. SDR / WebSDR)   
  
Terminal 2:   
  ssh name@remotecomputer  
  cd yaesu  
  sudo python3 key.py  
  o to turn power on  
  
Terminal 3:  
  ssh name@remotecomputer  
  cd yaesu  
  sudo python3 ft840_freq.py --port /dev/ttyUSB0 3.69 --mode LSB to set frequency and mode  
  aplay -D plughw:1,0 tune1.wav to start audio output with 440Hz tone  
  press y on Terminal 2 to turn PTT on  
  press x on Terminal 2 to turn PTT off  
  listen on your local receiver to the output of your remote transmitter. If the tone is stable,   
  LDG has finished tune procedure.  
  
Terminal 4:     
  cd yaesu  
  ./mic.sh start local audio  
  
Terminal 3:  
  ./server.sh start audio server on remote computer  
  press y on Terminal 2 to turn PTT on - now you can listen to your voice  
  press x on Terminal 2 to turn PTT off and stop your transmission  
  
Now you can listen to your local receiver and talk via the remote transmitter.   


####
