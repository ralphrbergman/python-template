# Python Template

### About
A modern Python 3.13+ template project structure with all the necessary
bells and whistles that should come with any Python project.

Features:
- Ruff for enforcing code to be up to standards (in this case PEP 8).
- Centralized application settings class powered by the pydantic-settings
  library.
- Logging for application monitoring.
- Docker Compose to containerize the project ensuring it runs on any
  system without changes in the environment affecting code.

### Prerequisites
- **Git** to clone the project repository.
- **Python** version `3.13` and up.
- Python's **pip** package manager if it is distributed separately from
  Python on your operating system.
- Python's **venv** virtual environment module, if it is also
  distributed separately.

### Installation
1. **Clone repository:**
   ```bash
   git clone https://github.com/ralphrbergman/python-template.git
   ```
2. **Change directory:**
   ```bash
   cd python-template
   ```
3. **Create Python virtual environment:**
   - **Linux/macOS:**
     ```bash
     python3 -m venv .venv
     ```
   - **Windows:**
     ```bat
     py -m venv .venv
     ```

     (or execute `python` command instead of `py`,
     depending on how Python was installed on Windows.)
4. **Activate virtual environment:**
   - **Linux/macOS:**
     ```bash
     source .venv/bin/activate
     ```
   - **Windows (Command Prompt):**
     ```bat
     .venv\Scripts\activate.bat
     ```
   - **Windows (PowerShell):**
     ```powershell
     .venv\Scripts\Activate.ps1
     ```

### Running
> [!NOTE]
> Must be within the Python virtual environment to follow
> direct Python execution step to have the necessary packages present.

1. Run Python directly:
   ```bash
   python src/main.py
   ```

### Usage
After following [Running](#running) section, you should see `Hello, World!`
in your terminal, congratulations, the project is working!

### Development
No info here.

### License
Project is licensed under the MIT software license.
View the copy of the license in [LICENSE.md](LICENSE.md) file, or
online at [opensource.org](https://opensource.org/license/mit).
