# File Hash Checker

## What is this tool?
A command line tool that generates MD5, SHA1, and SHA256 hashes 
of any file. Built for security analysts to quickly fingerprint 
files without opening them.

## Why use it?
When a suspicious file is found on a system, opening it directly 
is dangerous. This tool converts the file into a hash which can 
be checked against VirusTotal to determine if it is known malware.

## Hash Types Generated
- MD5
- SHA1
- SHA256

## How to run it
python hash.py [filename]

## Example
python hash.py suspiciousfile.exe (or any type of file)

## Output
File: suspiciousfile.exe
MD5:    a1b2c3...
SHA1:   d4e5f6...
SHA256: g7h8i9...

## Tools Used
- Python
- hashlib
- VirusTotal (for hash lookups)