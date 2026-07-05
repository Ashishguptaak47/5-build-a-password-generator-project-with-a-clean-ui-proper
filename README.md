# Secure Shield - Advanced Password Generator

A modern, responsive, and secure desktop password generator built using Python and **CustomTkinter**. It offers precise customization over password complexity, visual password strength evaluation, and history tracking.

## Features
- **Modern Dark UI**: Designed with clean aesthetic visuals.
- **Customizable Length**: Slider support from 8 to 64 characters.
- **Fine-Grained Controls**: Toggle uppercase, lowercase, numbers, symbols, and exclusions of similar-looking characters (e.g., `l`, `1`, `I`, `0`, `O`).
- **Password Strength Estimator**: Dynamic UI updates rating strength from "Weak" to "Very Strong" with color indicators.
- **Clipboard Integration**: Easy one-click copy to clipboard with responsive feedback.
- **Generation History**: Maintains a temporary history of recently generated passwords during the session.
- **Automated Tests**: Unit testing for the core cryptographic character selection algorithms.

## Prerequisites
- Python 3.8 or higher
- Tkinter (often pre-installed with standard Python distributions)

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python main.py
```

## Testing
Run tests using pytest:
```bash
pytest
```
