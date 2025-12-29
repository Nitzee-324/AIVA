# AIVA - AI-Driven Virtual Assistant for Desktop

A comprehensive voice-controlled desktop automation system that integrates email management, spreadsheet operations, web navigation, and system controls through natural language processing.

**Academic Project** | **Python** | **95% Task Completion Rate**

---

## 🎯 Overview

AIVA (Artificial Intelligence Virtual Assistant) is an intelligent automation platform that understands and executes 25+ natural language voice commands. It seamlessly integrates with Gmail, Microsoft Excel, and system-level operations to enhance productivity through hands-free interaction.

### Key Achievements
- **95% Task Completion Rate** - Reliable automation across all feature categories
- **25+ Natural Language Commands** - Intuitive voice interface with intelligent parsing
- **Real-time Performance Analytics** - Productivity scoring with mathematical algorithms
- **Intelligent Email Composition** - Template generation and voice-to-email parsing

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.8+ |
| **Speech Recognition** | Google Speech Recognition API |
| **Text-to-Speech** | pyttsx3 |
| **GUI Automation** | pyautogui |
| **Office Integration** | win32com.client (Excel COM Objects) |
| **Analytics & Visualization** | matplotlib, numpy |
| **System Control** | keyboard, pywin32 |

---

## ✨ Features

### 📧 Email Automation
- Voice-controlled Gmail composition
- Intelligent email address parsing from natural speech
- Automatic template generation based on subject keywords
- Pre-filled recipient and subject fields
- Secure email sending via keyboard shortcuts

### 📊 Excel Automation (15+ Operations)
- Create and manage worksheets
- Write data to specific cells with natural language
- Apply formulas (SUM, AVERAGE, MAX, MIN, COUNT)
- Format columns (currency, alignment, autofit)
- Row formatting (bold, freeze panes)
- Hyperlink insertion

### 🌐 Web Navigation
- Browser automation (Chrome, new tab, close tab)
- Website navigation (Gmail, YouTube, ChatGPT)
- Google search from voice commands
- Page refresh, scroll (up/down)

### ⚙️ System Controls
- Computer shutdown/restart (with confirmation)
- Screen lock
- Current time reporting
- Joke generation for entertainment

### 📈 Productivity Evaluation System
- Real-time performance metrics calculation
- Task completion rate tracking
- Response time analysis
- Scoring algorithm with weighted metrics:
  - Task Automation (20%)
  - Integration Success (20%)
  - ML Adaptation (25%)
  - Personalized Assistance (20%)
  - Response Efficiency (15%)
- Historical data tracking and visualization
- Performance trend analysis with matplotlib

---

## 📋 Prerequisites

- **Windows OS** (Required for win32com and system commands)
- **Python 3.8+**
- **Microsoft Excel** (for spreadsheet automation)
- **Microphone** (for voice input)
- **Speakers** (for voice feedback)
- **Internet Connection** (for speech recognition and web features)

---

## 🚀 Installation

### Step 1: Clone or Download the Repository
```bash
git clone https://github.com/your-academic-account/AIVA.git
cd AIVA
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv aiva_env
aiva_env\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

Or manually install:
```bash
pip install pyautogui keyboard pyttsx3 pyjokes SpeechRecognition pywin32 matplotlib numpy PyAudio
```

**Note for PyAudio Issues:**
If PyAudio installation fails, download the wheel file from [Unofficial Windows Binaries for Python](https://www.lfd.uci.edu/~gohlke/pythonlibs/) and install:
```bash
pip install PyAudio-0.2.11-cp39-cp39-win_amd64.whl
```

---

## 📁 Project Structure

```
AIVA/
├── aiva.py                              # Main application & voice command processor
├── aiva_productivity_evaluator.py       # Performance metrics & scoring system
├── fixed_test_file.py                   # Unit tests for core functionality
├── aiva_evaluation_history.json         # Historical performance data
├── README.md                            # This file
├── requirements.txt                     # Python dependencies
├── AIVA_component_scores.png            # Performance visualization
└── AIVA_performance_trends.png          # Trend analysis chart
```

### File Descriptions

| File | Purpose |
|------|---------|
| `aiva.py` | Core application with voice recognition, command processing, and automation logic |
| `aiva_productivity_evaluator.py` | Calculates productivity metrics with weighted scoring algorithm |
| `fixed_test_file.py` | Unit tests for email, Excel, web navigation, and system commands |
| `aiva_evaluation_history.json` | JSON log of all productivity evaluations with timestamps |

---

## ▶️ Running AIVA

### Start the Assistant
```bash
# Activate virtual environment (if created)
aiva_env\Scripts\activate

# Run AIVA
python aiva.py
```

AIVA will:
1. Launch Microsoft Excel automatically
2. Greet you with audio confirmation
3. Begin listening for voice commands
4. Execute commands and provide voice feedback

### Stop AIVA
Say: **"Exit"**, **"Stop"**, or **"Goodbye"**

---

## 🗣️ Voice Commands Reference

### Email Commands
```
"Send an email to [recipient] regarding [subject]"
"Email to [name] about [topic]"
"Open Gmail"
```

### Excel Commands
```
"Create new sheet"
"Write [text] in cell [A1]"
"Sum formula in cell [B5] for [B1 to B4]"
"Average in cell [C5] for [C1 to C4]"
"Bold row [1]"
"Currency format column [A]"
"Align center column [B]"
"Autofit columns"
"Freeze top row"
"Add hyperlink in cell [A1] to [https://example.com]"
```

### Web Navigation
```
"Open YouTube"
"Open ChatGPT"
"Search for [query]"
"New tab"
"Close tab"
"Scroll down"
"Scroll up"
"Refresh"
"Open Chrome"
```

### System Commands
```
"Time"                          (Current time)
"Joke"                          (Random joke)
"Shutdown"                      (Requires confirmation)
"Restart"                       (Requires confirmation)
"Lock screen"
"Who are you"
"What can you do"
```

---

## 📊 Productivity Evaluation

AIVA includes a sophisticated productivity measurement system that tracks performance across multiple dimensions.

### Running Evaluation
```bash
python aiva_productivity_evaluator.py
```

### Metrics Tracked
- **Task Completion Rate** - Percentage of successfully executed commands
- **Task Automation Score** - Effectiveness of automation across categories
- **Integration Score** - Seamless operation with external tools
- **ML Adaptation Score** - Learning capability from user patterns
- **Personalized Assistance Score** - Tailored responses and templates
- **Average Response Time** - Command execution speed

### Historical Performance
The system maintains evaluation records in `aiva_evaluation_history.json` for trend analysis:

```json
{
    "date": "2025-05-30 09:56:46",
    "productivity_score": 79.34,
    "task_completion_rate": 100.0,
    "avg_response_time": 1.56,
    "task_automation_score": 95.0,
    "integration_score": 80,
    "ml_adaptation_score": 90,
    "personalized_assistance_score": 85
}
```

---

## 🧪 Running Tests

Execute the comprehensive test suite:
```bash
python fixed_test_file.py
```

Tests cover:
- ✓ Speech recognition accuracy
- ✓ Voice synthesis functionality
- ✓ Email command parsing and composition
- ✓ Excel automation (cell writing, formulas, formatting)
- ✓ Web navigation commands
- ✓ System command execution
- ✓ Performance metric calculations

---

## 🔧 Troubleshooting

### 🎤 Microphone Issues
- Verify microphone is connected and set as default device
- Check Windows privacy settings: **Settings → Privacy & Security → Microphone**
- Allow AIVA app to access microphone
- Run AIVA with administrator privileges
- Test microphone in Windows Sound Settings

### 📊 Excel Automation Issues
- Ensure Microsoft Excel is installed (2016 or newer recommended)
- Run AIVA as Administrator (right-click → Run as Administrator)
- Verify pywin32 installation: `pip install --upgrade pywin32`
- Restart Excel if already running

### 🌐 Speech Recognition Issues
- Speak clearly and distinctly
- Reduce background noise
- Ensure internet connection (Google Speech Recognition requires it)
- Adjust microphone volume in Windows settings
- Check Google Cloud Speech API availability in your region

### 📦 Package Installation Issues
- Confirm Python version: `python --version` (should be 3.8+)
- Upgrade pip: `python -m pip install --upgrade pip`
- For PyAudio: Use pre-compiled wheel files (see Installation section)
- Install packages individually to identify issues: `pip install [package-name]`
- Check for conflicting packages

### 🚫 Permission Denied Errors
- Run PowerShell/Command Prompt as Administrator
- Verify Windows Defender/Antivirus isn't blocking the app
- Check file permissions in `C:\AIVA\` folder

---

## 📈 Performance Visualizations

The system generates visual analytics:

- **AIVA_component_scores.png** - Component-wise performance breakdown
- **AIVA_performance_trends.png** - Historical performance trends

View these images to analyze performance over time and identify optimization areas.

---

## 🔮 Future Enhancements

- [ ] Integration with Microsoft Outlook for calendar scheduling
- [ ] Support for Google Calendar and OneDrive
- [ ] Advanced NLP with transformer models for context understanding
- [ ] User preference learning and adaptation
- [ ] Mobile companion app for remote control
- [ ] Slack and Teams integration
- [ ] Advanced email scheduling and templates
- [ ] Database integration for task tracking
- [ ] Cloud synchronization for multi-device support

---

## ⚖️ License

This project is created for **educational purposes**. Please verify all automated actions, especially for system operations and email functionality, before relying on them in production environments.

---

## 👨‍💻 Author

Developed as an academic project exploring voice-controlled desktop automation and AI-driven productivity enhancement.

---

## 📝 Important Notes

⚠️ **Always verify automated system operations** before execution (shutdown, restart)  
⚠️ **Email functionality requires active Gmail account** with less secure apps enabled or app password generated  
⚠️ **Microphone requires proper Windows permissions** for speech recognition to function  
⚠️ **Run as Administrator** for full functionality of system commands and Excel automation

---

## 🤝 Contributing

Suggestions for improvements are welcome! Areas for contribution:
- Enhanced NLP and command parsing
- Additional office automation
- Cross-platform support
- Performance optimization

---

**Last Updated:** December 2025  
**Python Version:** 3.8+  
**Status:** Actively Maintained
