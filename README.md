# 🎯 Syntecxhub_DigitHunter - Cyberpunk Arcade Number Guessing Game

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-00f0ff?style=flat-square&logo=python)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-ff007f?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-39ff14?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-0b0f19?style=flat-square)

**Hunt down hidden digits with precision. A futuristic number guessing game with cyberpunk neon aesthetics.**

[Download Latest Release](#-downloads) • [Features](#-features) • [Installation](#-installation) • [Usage](#-usage)

</div>

---

## 🎯 About

**Syntecxhub_DigitHunter** is a professional desktop application where you become a digital hunter, tasked with finding hidden numbers through strategic guessing. Featuring dynamic difficulty levels, responsive feedback, and persistent score tracking to measure your hunting precision.

Built with **pure Python** and **Tkinter**, this application demonstrates clean OOP design, input validation, and modern UI/UX patterns suitable for portfolio projects.

---

## ✨ Features

- **🎮 Three Hunting Difficulty Levels**
  - 🟢 Easy: Hunt within 1-10
  - 🟡 Medium: Hunt within 1-50
  - 🔴 Hard: Hunt within 1-100

- **🏆 Persistent Best Score Tracking**
  - Automatically saves your lowest attempt count
  - Session data persists across app restarts
  - Displays personal records in real-time

- **🌌 Cyberpunk Neon Aesthetic**
  - Deep space background (#0b0f19)
  - Cyan and pink neon accents
  - Modern monospace typography
  - Responsive UI with TTK styling

- **🛡️ Input Validation**
  - Validates numeric input only
  - Prevents crashes from invalid data
  - Friendly error messages

- **⌨️ Keyboard Support**
  - Press **Enter** to submit guesses
  - Click buttons or use keyboard

- **🎯 Smart Hunting Feedback System**
  - Real-time hunt status (TOO LOW / TOO HIGH)
  - Attempt counter tracks precision
  - Hunt success detection with celebration message

---

## 📥 Downloads

- **[DigitHunter.exe](https://github.com/LegendarySumit/syntecxhub-digithunter/releases/latest)** - Standalone Windows executable
- **[Source Code](https://github.com/LegendarySumit/syntecxhub-digithunter)** - Full GitHub repository

---

## 🚀 Installation

### Option 1: Download Executable (Recommended for Windows)
1. Download `DigitHunter.exe` from [Releases](https://github.com/LegendarySumit/syntecxhub-digithunter/releases)
2. Double-click to launch
3. No installation required!

### Option 2: Run from Source

**Requirements:**
- Python 3.10 or higher
- Windows, Linux, or macOS

**Steps:**

```bash
# Clone the repository
git clone https://github.com/LegendarySumit/syntecxhub-digithunter.git
cd syntecxhub-digithunter

# Run the game
python game.py
```

Or use the convenient run scripts:
- **Windows**: Double-click `run.bat`
- **Linux/macOS**: Run `./run.sh`

---

## 🎮 How to Hunt

1. **Select Hunt Difficulty**
   - Choose from 3 difficulty levels using the dropdown
   - Game automatically resets when difficulty changes

2. **Make Your Hunt**
   - Enter a digit in the input field
   - Press **Enter** or click **Submit Guess**

3. **Follow the Hunt Trail**
   - ❌ TOO LOW! 📈 - Your guess is below the hidden digit
   - ❌ TOO HIGH! 📉 - Your guess is above the hidden digit
   - ✅ HUNTED! - You successfully found the digit!

4. **Beat Your Best Hunt Score**
   - Try to find the digit with fewer attempts
   - Your personal record is saved automatically
   - Compete against yourself!

5. **Hunt Again**
   - Click **🔄 Restart Game** to start fresh
   - Select a different difficulty for new challenges

---

## 💻 System Requirements

| Component | Requirement |
|-----------|-------------|
| **OS** | Windows 7+, Linux, macOS |
| **Python** | 3.10+ (for source) |
| **RAM** | 50 MB minimum |
| **Disk** | ~12 MB (executable) |
| **Display** | 1024x768 minimum |

---

## 🏗️ Architecture Highlights

### Code Quality Features

**1. Dynamic Difficulty Mapping**
```python
self.difficulty_settings = {
    "🟢 Easy (1-10)": (1, 10),
    "🟡 Medium (1-50)": (1, 50),
    "🔴 Hard (1-100)": (1, 100)
}
```
- Clean dictionary-based configuration
- No messy if-else chains
- Easy to extend with new difficulties

**2. State Management & UX Safety**
```python
self.guess_entry.config(state="disabled")
self.submit_btn.config(state="disabled")
```
- Input validation via `.isdigit()`
- Prevents unhandled crashes
- Disables controls after win state
- Players must explicitly choose "Restart"

**3. Persistent Score Tracking**
- JSON-based session storage
- Survives app restarts
- Tracks lowest attempt count
- Automatic save on new records

**4. Clean OOP Design**
- Single `DigitHunterGame` class
- Encapsulated game logic
- Separated UI building and logic
- Easy to maintain and extend

---

## 📊 Hunting Statistics

- **Average Hunt Time**: 2-5 minutes per round
- **Easy Hunt Average**: 3-4 attempts
- **Medium Hunt Average**: 6-8 attempts
- **Hard Hunt Average**: 10-15 attempts

---

## 🔄 Version History

### v1.0.0 (Initial Release)
- ✅ Full digit hunting gameplay
- ✅ Three difficulty levels
- ✅ Cyberpunk neon UI
- ✅ Best score persistence
- ✅ Input validation
- ✅ Standalone .exe distribution

---

## 🤝 Contributing

Found a bug or have a feature idea? Feel free to:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📜 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

**You are free to:**
- ✅ Use this commercially
- ✅ Modify and distribute
- ✅ Include in your portfolio
- ✅ Use as a learning resource

---

## 👨‍💻 Developer

**Built by:** Legendary Sumit  
**GitHub:** [@LegendarySumit](https://github.com/LegendarySumit)  
**Year:** 2026

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/LegendarySumit/syntecxhub-digithunter/issues)
- **Questions**: Open a discussion on GitHub
- **Report Bug**: Create an issue with reproduction steps

---

## 🎨 Color Palette

The cyberpunk aesthetic uses a carefully crafted neon color scheme:

| Element | Hex Color | Name |
|---------|-----------|------|
| Background | `#0b0f19` | Deep Space |
| Cards | `#171e30` | Card Background |
| Text | `#e2e8f0` | Clean White |
| Accent (Primary) | `#00f0ff` | Cyan Neon |
| Accent (Secondary) | `#ff007f` | Pink Neon |
| Success | `#39ff14` | Neon Green |

---

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/LegendarySumit/syntecxhub-digithunter.git

# Install (if needed - Python only)
cd syntecxhub-digithunter

# Run
python game.py
```

---

<div align="center">

**Made with 🎯 and ❤️ by Legendary Sumit**

[⬆ Back to top](#-syntecxhub_digithunter---cyberpunk-arcade-number-guessing-game)

</div>
