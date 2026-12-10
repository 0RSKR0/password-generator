# Password Generator

A simple offline command-line password generator written in Python.

---
## Features
- Generate random passwords.
- Generate multiple passwords in a single execution.
- Configure password length.
- Customize the symbols included in generated passwords.
- Cryptographically secure random selection using Python's `secrets` module.


## Requirements
- Python 3


## Installation
Clone the repository:
```bash
git clone https://github.com/0RSKR0/password-generator.git
cd password-generator
```


## Usage

**Windows:**
```powershell
python password-generator.py --length 20 --count 5
python password-generator.py --symbols '$#%&'
```

**Linux / macOS:**
```bash
python3 password-generator.py --length 20 --count 5
python3 password-generator.py --symbols '$#%&'
```

## License
> [!NOTE]
> This project is licensed under the MIT License. You are free to use, modify, and distribute this software under its terms. See the [LICENSE](LICENSE) file for details.