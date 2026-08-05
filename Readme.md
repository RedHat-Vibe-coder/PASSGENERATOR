# PASSGENERATOR v1.1.0

A lightweight command-line tool designed to instantly create custom numeric password/PIN wordlists for security auditing and testing. It supports custom digit formatting (with leading zeros) and exports sequential combinations directly to plain text files (`.txt`).

## Creator & Version

- **Creator:** Ravaha Rizwan
- **Version:** 1.1.0 (Advanced)
- **Language:** Python 3.x

## Features

- **Customizable Digit Padding:** Easily generate padded PINs (e.g., 4-digit, 8-digit).
- **Sequential Wordlist Generation:** Automatically pads numbers with leading zeros up to your specified length.
- **Input Validation:** Built-in error handling for user inputs.
- **Styled Terminal Interface:** Clean interface with custom terminal block headers.

## Requirements

- Python 3.6 or higher
- *(Optional)* `pyfiglet` (for extended ASCII art header rendering)

## Usage

1. **Run the script:**
   ```bash
   python password.py<div align="center">

# 🔑 PASSGENERATOR

**v1.1.0 (Advanced)**

A lightweight, powerful CLI tool designed for security professionals and penetration testers to instantly generate custom numeric password/PIN wordlists.

![Python Version](https://img.shields.io/badge/Python-3.6%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Purpose](https://img.shields.io/badge/Purpose-Security%20Auditing-red.svg)

---

</div>

## 📌 Overview

**PASSGENERATOR** allows you to seamlessly construct sequential numeric wordlists complete with zero-padding (e.g., `0001`, `0002`). Perfect for brute-force auditing, PIN testing, and custom list creation.

## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| 🔢 **Custom Digit Padding** | Define exact length formatting (e.g., 4-digit, 8-digit PINs) |
| ⚡ **Instant Export** | Outputs raw sequential combinations straight to `.txt` files |
| 🛡️ **Built-in Validation** | Handles invalid entries gracefully without crashing |
| 🎨 **Terminal Styling** | Clean terminal interface featuring ANSI block headers |

---

## 🛠️ Requirements

- **Python:** `3.6` or higher
- **Optional Dependency:** `pyfiglet` *(for ASCII art headers)*

```bash
🚀 Quick Start & Usage

    Clone the repository:
    Bash

    git clone [https://github.com/your-username/passgenerator.git](https://github.com/your-username/passgenerator.git)
    cd passgenerator

    Run the tool:
    Bash

    python password.py

    Follow the interactive prompts:
    Plaintext

    [1] Enter length/digits  👉 4
    [2] Enter limit number   👉 9999
    [3] Enter output name    👉 my_wordlist

    Result: Your list is exported to my_wordlist.txt in the current directory!

📄 Output Example

If you set Length = 4 and Limit = 5:
Plaintext

0000
0001
0002
0003
0004
0005

👤 Author

    Creator: Ravaha Rizwan

    Version: 1.1.0

    ⚠️ DISCLAIMER

    This tool is strictly developed for educational purposes and authorized security auditing/penetration testing only. The developer assumes no liability for misuse or damage caused by this program.
pip install pyfiglet
