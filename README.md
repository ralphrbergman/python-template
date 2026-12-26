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
- **Docker, Docker Engine & Docker Compose (v2)**
  Required to run and build container image.
  [Docker Engine installation](https://docs.docker.com/engine/install/),
  [Docker Compose installation](https://docs.docker.com/compose/).
  On Linux/macOS, you can also run via [Docker Desktop](https://docs.docker.com/desktop/).

  On Linux, if you prefer not to prefix Docker commands with `sudo` or `doas`, see the
  [Linux-post installation](https://docs.docker.com/engine/install/linux-postinstall/).

  Verify with `docker version && docker compose version`.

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
5. **Install dependencies:**
   - **Production environment:**
     ```bash
     pip install .
     ```
   - **Development environment:**
     ```bash
     pip install -e . --group dev
     ```
6. **Create configuration file(s):**
   - **.env file:**
     ```bash
     cp config/.env.example config/.env
     ```
   - **app.toml file:**
     ```bash
     cp config/app.example.toml config/app.toml
     ```
> [!TIP]
> If you prefer not building the Docker container separately
> from running the container, follow [Running](#running) second option.
7. **Build Docker image:**
   ```bash
   docker compose build
   ```

### Installation (Optional)
1. **Setup application logging with logging to disk:**
   1. **Turn** `disk_logging_enabled` **into** `true` **in** `app.toml` **config. file.**
   2. **Create logging directory:**
      - **Linux/macOS:**
        ```bash
        sudo mkdir -p /var/log/python-template
        sudo chown $USER:$USER /var/log/python-template
        chmod 750 -R /var/log/python-template
        ```
      - **Windows (Command Prompt):**
        ```bat
        mkdir "%LOCALAPPDATA%\python-template\Logs"
        echo %LOCALAPPDATA%\python-template\Logs
        ```
      - **Windows (PowerShell):**
        ```powershell
        $LogDir = Join-Path $env:LOCALAPPDATA "python-template\Logs"
        New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
        Write-Output $LogDir
        ```
   3. **Point to directory in configuration file:**
      Open `config/app.toml` config. file and under `[application.logging]`
      `directory` parameter paste in **Create logging directory** step output
      from your shell.

### Running
> [!NOTE]
> Must be within the Python virtual environment to follow
> direct Python execution step to have the necessary packages present.

1. **Run Docker container:**
   ```bash
   docker compose up -d
   ```
2. **Build & Run Docker container:**
   ```bash
   docker compose up -d --build
   ```
3. **Run Python directly:**
   ```bash
   python src/main.py
   ```

### Usage
After following [Running](#running) section, you should see `Hello, World!`
in your terminal, congratulations, the project is working!

#### Docker Logs
```bash
docker logs -f app-prod
```

### Updating
> [!NOTE]
> Must be within the Git repository directory and
> activated virtual environment to follow these steps.

1. **Pull down changes:**
   ```bash
   git pull
   ```
2. **Update dependencies:** Follow step 5 in [Installation](#installation).
3. **Re-create configuration file(s):** Follow step 6 in
   [Installation](#installation).
4. **Re-build Docker image:** Follow step 7 in [Installation](#installation)

### Development
> [!NOTE]
> Must be at project root directory and activated virtual environment
> to follow these steps.

1. **Run Ruff checks for linting and formatting issues:**
   - **Linting:**
     ```bash
     ruff check
     ```
   - **Formatting:**
     ```bash
     ruff format --check
     ```

### License
Project is licensed under the MIT software license.
View the copy of the license in [LICENSE.md](LICENSE.md) file, or
online at [opensource.org](https://opensource.org/license/mit).
