#Starting date: 14dec2026

#First, start using git in CLI and geting the work done (less than 1w)
#Start with basics ML techniques from sklean (less than 1w)

#Get data from someplace to start constructing the porfolio (less than 1w) -> Brazilian workspace (can work both with equity and credit)
#Inputing the code inside the optimizer (need to code the optimizer) (less than 1w)

#Ultimate goal, use Reinforcement Learning to make some tests with the selection

#This is the first code to develop the project in CQF
#The challenge is to develop and test the strategies for Black-Litterman portfolio construction

## Python setup on Windows

From the project folder in PowerShell, create the environment with Python 3.11 and install the pinned dependencies.

```powershell
python3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe test.py
```

If Python 3.11 is installed but `python3.11` is unavailable, use `py -3.11` or the full path to your Python 3.11 executable for the first command.

In VS Code, run **Python: Select Interpreter** and choose `.venv\Scripts\python.exe`. Open a new terminal after switching interpreters. Calling `.venv\Scripts\python.exe` directly works without activating the environment and ensures pip installs into the same environment that runs the script.

`test.py` reads the `macro_data` sheet from `profit_feeder.xlsm`. If your workbook is stored elsewhere, update `spath_profit` in `test.py`.

