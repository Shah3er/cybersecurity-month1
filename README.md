Cybersecurity Month 1 Project

Arch Technologies

Overview

This project focuses on understanding basic cybersecurity attack techniques in a controlled and ethical environment. It consists of two tasks designed to demonstrate how attackers can monitor network traffic and capture user input, as well as why these techniques are considered serious security risks.

All work in this project is for educational purposes only and was performed on the developer’s own system.

Task 1: Basic Network Sniffer
Objective

To understand how data flows across a network and how packets are structured by capturing and analyzing network traffic.

Description

A Python-based network sniffer was created using the scapy library. The program captures a limited number of packets and displays:

Protocol type (TCP / UDP)

Source IP address and port

Destination IP address and port

No payload data is inspected, ensuring privacy and ethical use.

Key Concepts Demonstrated

Packet sniffing

IP, TCP, and UDP headers

Network traffic analysis

Importance of packet capture drivers on Windows (Npcap)

Requirements

Python 3.x

Scapy library

Npcap (WinPcap-compatible mode)

Administrator privileges (Windows)

File

task1_sniffer.py

Task 2: Keylogger (Educational Simulation)
Objective

To understand how keystroke logging works and analyze the security and privacy risks associated with it.

Description

A basic keylogger simulation was implemented using Python’s pynput library. The program:

Captures keystrokes locally

Logs them into a text file (keystrokes.txt)

Stops execution when the ESC key is pressed

The keylogger does not transmit data externally and is strictly for educational demonstration.

Security Risks Discussed

Theft of passwords and sensitive data

Privacy invasion

Malware and spyware attacks

Importance of endpoint security and antivirus detection