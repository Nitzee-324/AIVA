AIVA - Artificial Intelligence Virtual Assistant
Project Overview
AIVA is a powerful voice-controlled virtual assistant that helps automate daily tasks. This assistant can:

Send emails through Gmail
Control and automate Microsoft Excel
Navigate the web and perform searches
Execute system commands
Provide information and entertainment

The project includes a productivity evaluation module that measures AIVA's performance and a test suite to ensure functionality.
Table of Contents

Prerequisites
Installation Guide
Project Structure
Running AIVA
Voice Commands
Productivity Evaluation
Running Tests
Troubleshooting
Future Improvements

Prerequisites

Windows operating system (Required for certain system commands and win32com)
Python 3.8 or newer
Microsoft Excel installed (for Excel automation features)
Microphone for voice input
Speakers for voice output
Internet connection

Installation Guide
Step 1: Install Python

Download Python from python.org
Run the installer
Important: Check "Add Python to PATH" during installation
Complete the installation

To verify Python installation, open Command Prompt and type:
python --version
Step 2: Create a Virtual Environment (Recommended)
# Navigate to your project folder
cd path\to\AIVA_project

# Create virtual environment
python -m venv aiva_env

# Activate virtual environment
aiva_env\Scripts\activate
Step 3: Install Required Packages
With your virtual environment activated, install all required packages:
pip install pyautogui
pip install keyboard
pip install pyttsx3
pip install pyjokes
pip install SpeechRecognition
pip install pywin32
pip install matplotlib
pip install numpy
pip install PyAudio
Note for PyAudio: If you encounter installation issues, download the appropriate wheel file from Unofficial Windows Binaries for Python and install with:
pip install [downloaded-PyAudio-wheel-file].whl
Project Structure

aiva.py: Main assistant module with voice interaction and task execution
aiva_productivity_evaluator.py: Module for measuring assistant performance
test_AIVA.py: Unit tests for AIVA functionality

Running AIVA

Ensure your microphone and speakers are connected and working
Navigate to your project directory
Activate your virtual environment if you created one:
aiva_env\Scripts\activate

Run AIVA:
python aiva.py

AIVA will greet you and begin listening for commands

Voice Commands
AIVA responds to a wide variety of voice commands. Here are some examples:
Email Commands

"Send an email to [recipient] regarding [subject]"
"Email to [name] about [subject]"

Excel Commands

"Create new sheet"
"Write [text] in cell [cell reference]" (e.g., "Write Quarterly Sales in cell A1")
"Sum formula in cell [cell] for [range]" (e.g., "Sum formula in cell B5 for B1 to B4")
"Bold row [number]"
"Currency format column [letter]"
"Autofit columns"
"Freeze top row"

Web Navigation

"Open Gmail"
"Open YouTube"
"Open ChatGPT"
"Search for [query]"
"New tab"
"Close tab"
"Refresh"
"Scroll down"
"Scroll up"

System Commands

"Time" (tells current time)
"Joke" (tells a joke)
"Open Chrome"
"Shutdown" (requires confirmation)
"Restart" (requires confirmation)
"Lock screen"

General Commands

"Who are you"
"What can you do"
"Exit" or "Stop" or "Goodbye" (to close AIVA)

Productivity Evaluation
The productivity evaluator measures AIVA's performance based on:

Task automation success
Integration with tools
Machine learning adaptation
Personalized assistance
Response time

To run a performance evaluation:
python aiva_productivity_evaluator.py
This will:

Run mock tests of AIVA's capabilities
Calculate productivity metrics
Generate performance visualizations
Save results for historical comparison

Running Tests
AIVA includes a comprehensive test suite to verify functionality:
python test_AIVA.py
This runs unit tests for core features including:

Speech synthesis
Command recognition
Email processing
Excel automation
Web navigation
Performance metrics

Troubleshooting
Microphone Issues

Ensure your microphone is connected and set as the default recording device
Check Windows privacy settings to allow apps to access the microphone
Try running AIVA with administrator privileges

Excel Automation Issues

Ensure Microsoft Excel is installed
Run AIVA with administrator privileges
Check that pywin32 is properly installed

Speech Recognition Issues

Speak clearly and in a quiet environment
Check your internet connection (speech recognition requires internet)
Try adjusting your microphone volume

Package Installation Issues

Make sure you're using the correct Python version
For PyAudio issues, use the wheel file method mentioned above
Try installing packages one by one to identify problematic dependencies

Future Improvements
Planned enhancements for AIVA include:

Integration with more productivity tools and services
Expanded natural language understanding
Personalized learning based on user preferences
Mobile companion app
Calendar and scheduling features


Note: This project is for educational purposes. Always verify the actions of automated tools, especially for system operations and email functionality.