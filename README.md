# Flipper Zero Scripts Database

A collection of Flipper Zero scripts and tools for various security research and penetration testing scenarios.

## 📁 Contents

### Scripts

#### [Screentime Breaker](./scripts/screentime/)
A suite of tools for analyzing and bypassing iOS/macOS Screen Time restrictions.

**Features:**
- Python-based brute force tools
- TUI (Terminal User Interface) for interactive testing
- Advanced attack vectors
- Lua scripts for direct Flipper Zero integration

**Files:**
- `advanced_screentime_breaker.py` - Advanced Screen Time bypass techniques
- `screentime_bruteforce.py` - Brute force attack implementation
- `run.py` - Main entry point
- `tui.py` - Interactive terminal interface
- `utilities.py` - Helper functions
- `screentime_bruteforce.lua` - Flipper Zero script

**Documentation:**
- [Guide](./docs/GUIDE.md) - Detailed setup and usage guide
- [Implementation Summary](./docs/IMPLEMENTATION_SUMMARY.md) - Technical details
- [Direct Attack README](./docs/DIRECT_ATTACK_README.md) - Direct attack methods
- [BadUSB Instructions](./docs/BADUSB_INSTRUCTIONS.md) - USB-based attack instructions

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Flipper Zero (for Lua scripts)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/flipper-db.git
cd flipper-db

# Install dependencies for screentime scripts
cd scripts/screentime
pip install -r requirements.txt
```

### Usage

```bash
# Run interactive TUI
python tui.py

# Run brute force attack
python run.py

# Use direct attack
python advanced_screentime_breaker.py
```

## 📖 Documentation

Each script category has its own documentation in the `docs/` folder:

- **GUIDE.md** - Complete setup and usage guide
- **IMPLEMENTATION_SUMMARY.md** - Technical implementation details
- **DIRECT_ATTACK_README.md** - Information about direct attack methods
- **BADUSB_INSTRUCTIONS.md** - BadUSB-specific instructions

## ⚠️ Disclaimer

These tools are provided for **authorized security research and testing only**. Users are responsible for:
- Obtaining proper authorization before testing
- Complying with all applicable laws and regulations
- Using these tools ethically and responsibly

Unauthorized access to computer systems is illegal.

## 📝 License

[Add your license here]

## 🤝 Contributing

This repository will grow over time with more Flipper Zero scripts. To contribute:

1. Create a new directory in `scripts/` with your script category
2. Include relevant documentation
3. Add setup instructions
4. Submit a pull request

## 📧 Contact

For questions or issues, please open an issue on this repository.

---

**Created:** 2026-11-14
**Last Updated:** 2026-11-14
