================================================================================
                              PASSGENERATOR v1.1.0
================================================================================
Creator     : Ravaha Rizwan
Version     : 1.1.0 (Advanced)
Language    : Python 3.x

DESCRIPTION
--------------------------------------------------------------------------------
PASSGENERATOR is a lightweight command-line tool designed to instantly create 
custom numeric password/PIN wordlists for security auditing and testing. It 
supports custom digit formatting (with leading zeros) and exports sequential 
combinations directly to plain text files (.txt).

FEATURES
--------------------------------------------------------------------------------
- Customizable numeric digit padding (e.g., 4-digit, 8-digit PINs).
- Instant sequential wordlist generation with leading zeros.
- Built-in user input validation and error handling.
- Styled terminal interface with custom ANSI block headers.

REQUIREMENTS
--------------------------------------------------------------------------------
- Python 3.6 or higher
- Optional: pyfiglet (for extended ASCII art header rendering)

USAGE
--------------------------------------------------------------------------------
1. Run the script:
   python password.py

2. Follow the on-screen prompts:
   [1] Enter the required password length/digits (e.g., 4)
   [2] Enter the final number limit (e.g., 9999)
   [3] Enter the desired output file name (e.g., my_wordlist)

3. The generated output file will be saved as '<filename>.txt' in the same directory.

DISCLAIMER
--------------------------------------------------------------------------------
This tool is created strictly for educational purposes and authorized penetration 
testing/security auditing only. Misuse of this software is the sole responsibility 
of the end user.
================================================================================
