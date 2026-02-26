# Ethereum Wallet Generator (24 words -> .xlsx)

Generate Ethereum wallets and save them in an Excel file.

Supported platforms:
- macOS / Linux
- Windows

## Beginner Method (macOS / Linux)

1. Open repo on GitHub.
2. Click `Code` -> `Download ZIP`.
3. Extract ZIP.
4. Open terminal in extracted folder.
5. Run:

```bash
chmod +x easy_start.sh
./easy_start.sh
```

What this does automatically:
- creates Python virtual environment (`.venv`)
- installs dependencies from `requirements.txt`
- starts wallet generator

When asked, enter wallet count like `10`, `100`, `1000`, `100000`.

Output file:

```text
ethereum-wallets-YYYYMMDD-HHMMSS.xlsx
```

Excel columns:
- `No`
- `Ethereum Address`
- `Private Key`
- `Seed Phrase (24 words)`

## Manual Method (macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
python3 wallet_generator.py
```

## Manual Method (Windows)

### PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py wallet_generator.py
```

### Command Prompt (CMD)

```cmd
py -m venv .venv
.\.venv\Scripts\activate.bat
py -m pip install -r requirements.txt
py wallet_generator.py
```

## Run without prompt

macOS / Linux:

```bash
python3 wallet_generator.py --count 100 --output ./wallets.xlsx
```

Windows:

```powershell
py wallet_generator.py --count 100 --output .\wallets.xlsx
```

## Important

- `pip install.py` is invalid.
- Use `pip3` for macOS/Linux.
- Use `py -m pip` for Windows.
- No custom environment variable is required.

## Why `__pycache__` appears

Python creates `__pycache__` automatically when scripts run.  
It is temporary and ignored by `.gitignore`.

## Security

- Run only on your own machine
- Prefer offline generation
- Never upload generated `.xlsx` files

## License

MIT. See [LICENSE](./LICENSE).
