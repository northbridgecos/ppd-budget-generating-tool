# PPD Budget Generating Tool
Formats and calculates PPD budget for DSSI upload.  
Processes locally on your machine. No data is shared outside of your local environment.

## Download
[**Click here to download the latest version**](https://github.com/northbridgecos/ppd-budget-generating-tool/releases/download/v1.0.0/PPDBudgetGeneratingTool.zip)

### Preview
![App](/assets/app.png)

### Original
![Original](/assets/original.png)

### Formatted
![Formatted](/assets/formatted.png)

## To Use
1. Download the Yardi report
- Yardi Voyager 7s
- Reports
- Financial
- Financial Analytics
- Follow propmpt on the app for inputs and filters
- Excel
2. Launch the PPD Budget Generating Tool app
3. Choose input file (downloaded from Yardi in step 1)
4. Press 'Generate PPD'

## Built with 
* **Python 3.x** - Core programming language.
* **Tkinter** - For the graphical user interface.
* **Pandas** - Used for data manipulation and Excel aggregation.
* **PyInstaller** - Used to compile the source into a standalone executable.

## Developers
1. Make sure Python is installed
2. Clone the repository  
`git clone https://github.com/northbridgecos/ppd-budget-generating-tool.git`
3. Navigate to the folder  
`cd ppd-budget-generating-tool`
4. Install necessary libraries  
`pip install pandas xlsxwriter`
or
`pip install -r requirements.txt`
5. Run the application  
`python src/main.py`

## Architecture
* `main.py`: Handles the Tkinter GUI logic, file dialogs, and user interactions.
* `process.py`: Contains the processing logic. Reads the Yardi report, cleans the data, and formats the Excel output.

## Package exe
`pyinstaller --noconfirm --onefile --windowed --name "PPDBudgetGeneratingTool" src/main.py`