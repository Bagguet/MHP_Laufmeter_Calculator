# MHP Laufmeter Calculator

A Python application for calculating laufmeter measurements from Word documents (.docx) with a user-friendly GUI.

## Features

- Load and process Word documents (.docx)
- Extract and calculate laufmeter measurements from tables
- Simple and intuitive graphical user interface
- Generate reports with calculated values

## Requirements

- Python 3.8+
- python-docx
- tkinter (included in Python standard library)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/mhp-laufmeter-calculator.git
   cd mhp-laufmeter-calculator
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # On Windows
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:

   ```bash
   python main.py
   ```

2. Click the "Wybierz plik" button to select a Word document.
3. The application will process the document and display the calculated laufmeter values.

## Download

You can download the latest pre-built Windows executable from the [Releases](https://github.com/yourusername/mhp-laufmeter-calculator/releases) page.

## Building the Executable

Alternatively, you can build the executable from source:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name="MHP_Laufmeter_Calculator" main.py
```

The executable will be created in the `dist` directory.

## Project Structure

- `main.py` - Main application entry point
- `gui.py` - GUI implementation using tkinter
- `docxReading.py` - Document processing logic
- `requirements.txt` - Project dependencies
