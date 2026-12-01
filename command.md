# Python 常用指令

依 WSL、PowerShell 與 Cmder 分別整理，專案路徑以目前的 `D:\PY_REPO\flyday` 為例。

[WSL](#wsl) · [PowerShell](#powershell) · [Cmder](#cmder)

- WSL 區塊使用 Bash；PowerShell 區塊使用 Windows PowerShell／PowerShell；Cmder 區塊使用 Windows CMD／Clink。
- Cmder 可以開啟不同 shell；若開的是 PowerShell 分頁，請使用 PowerShell 區塊的指令。[Cmder 官方說明](https://cmder.app/)
- WSL 使用 Linux 家目錄下的 `~/.venvs/flyday`；PowerShell 與 Cmder 都使用 Windows Python，可共用專案內的 `venv/windows`，但各終端機仍需各自啟用。Windows 環境位於本專案已忽略的 `venv/` 目錄內。[venv 官方說明](https://docs.python.org/3/library/venv.html)
- 啟用虛擬環境後統一使用 `python -m pip`，讓 pip 對應目前的 Python。[pip 官方說明](https://pip.pypa.io/en/stable/user_guide/)
- 以下為指令速查，依需要選擇執行；`requests` 僅作套件名稱範例。

## WSL

### 1. 進入專案與檢查 Python

```bash
cd /mnt/d/PY_REPO/flyday

# 查看版本與執行檔位置
python3 --version
command -v python3
python3 -c "import sys; print(sys.executable)"
```

### 2. 建立、啟用與離開虛擬環境

首次建立於 Linux 家目錄，專案仍可保留在 `/mnt/d/PY_REPO/flyday`。本專案曾在 Windows 掛載目錄建立環境時遇到啟用腳本的權限錯誤，因此 WSL 的環境改放在 Linux 檔案系統。[WSL 檔案權限說明](https://learn.microsoft.com/en-us/windows/wsl/file-permissions)

```bash
python3 -m venv ~/.venvs/flyday
```

每次開啟新終端機後啟用：

```bash
source ~/.venvs/flyday/bin/activate

# 確認目前使用虛擬環境內的 Python 與 pip
python --version
python -c "import sys; print(sys.executable)"
python -m pip --version
```

離開環境：

```bash
deactivate
```

以下 WSL 指令以已啟用虛擬環境為前提。

#### 建立失敗時的排查方式

若看到 `ensurepip ... returned non-zero exit status 1`，這是外層錯誤，可在建立失敗的環境內重跑以下指令，查看詳細原因並嘗試補裝 pip。[ensurepip 官方說明](https://docs.python.org/3/library/ensurepip.html)

```bash
# 此路徑對應舊指令 python3 -m venv venv/wsl 留下的環境
venv/wsl/bin/python3 -Im ensurepip --upgrade --default-pip
```

若出現 `Operation not permitted`，且路徑指向 `/mnt/d/.../bin/activate*` 等檔案，請改用上方 `~/.venvs/flyday` 的建立與啟用指令。只有看到缺少 `ensurepip` 或 `venv` 模組時，才需檢查對應 Python 版本的系統套件；單憑外層訊息無法判定是缺套件。

### 3. 套件管理

| 用途 | 指令 |
| --- | --- |
| 更新 pip | `python -m pip install --upgrade pip` |
| 安裝套件 | `python -m pip install requests` |
| 更新套件 | `python -m pip install --upgrade requests` |
| 移除套件 | `python -m pip uninstall requests` |
| 列出已安裝套件 | `python -m pip list` |
| 查看套件資訊 | `python -m pip show requests` |
| 列出可更新套件 | `python -m pip list --outdated` |
| 檢查套件相依衝突 | `python -m pip check` |
| 查看目前環境的套件版本清單 | `python -m pip freeze` |

一般 Python 專案可從需求檔安裝套件：

```bash
python -m pip install -r requirements.txt
```

本專案的核心指令使用標準函式庫；既有 `requirements.txt` 包含 Windows 打包用途的依賴，執行核心功能可直接跳到第 5 節，完整打包依 PowerShell 或 Cmder 區塊操作。

匯出目前環境的套件版本，保留原有需求檔：

```bash
python -m pip freeze > requirements.freeze.txt
```

需要以目前環境覆寫專案需求檔時：

```bash
python -m pip freeze > requirements.txt
```

### 4. 執行、除錯與工具

| 用途 | 指令 |
| --- | --- |
| 進入互動模式 | `python` |
| 執行一行程式 | `python -c "print('Hello, Python')"` |
| 執行後保留互動模式 | `python -i info.py` |
| 執行時不產生 `.pyc` | `python -B info.py` |
| 即時輸出，不緩衝標準輸出 | `python -u info.py` |
| 使用內建除錯器 | `python -m pdb info.py` |
| 檢查語法並產生位元組碼，不執行腳本 | `python -m py_compile migrate.py leave.py` |
| 查看模組說明 | `python -m pydoc json` |
| 驗證並格式化顯示 JSON | `python -m json.tool conf/config.json` |

互動模式輸入 `exit()` 離開；除錯器可用 `n` 執行下一行、`s` 進入函式、`c` 繼續、`p 變數名稱` 查看值、`q` 離開。

### 5. Flyday 操作與測試

在專案根目錄執行，依需要選擇單一指令：

| 用途 | 指令 |
| --- | --- |
| 查詢目前專案工時 | `python info.py` |
| 記錄請假 | `python leave.py` |
| 產生排程並寫入累積紀錄 | `python migrate.py` |
| 重算專案剩餘工時與優先級 | `python repair.py` |
| 備份並撤回最大日期的全部紀錄 | `python undo.py` |
| 執行既有請假測試 | `python test_leave.py` |

若其他專案使用 `unittest` 且將測試放在 `tests/`，可使用測試探索；本專案的請假測試直接使用上表指令。[unittest 官方說明](https://docs.python.org/3/library/unittest.html)

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## PowerShell

### 1. 進入專案與檢查 Python

以下使用 PowerShell：

```powershell
Set-Location 'D:\PY_REPO\flyday'

# 查看版本與執行檔位置
python --version
Get-Command python
python -c "import sys; print(sys.executable)"
```

### 2. 建立、啟用與離開虛擬環境

首次建立：

```powershell
python -m venv venv\windows
```

PowerShell 每次開啟新終端機後啟用：

```powershell
.\venv\windows\Scripts\Activate.ps1

# 確認目前使用虛擬環境內的 Python 與 pip
python --version
python -c "import sys; print(sys.executable)"
python -m pip --version
```

也可直接指定環境內的 Python，例如在 PowerShell 執行：

```powershell
.\venv\windows\Scripts\python.exe info.py
```

離開已啟用的環境：

```powershell
deactivate
```

以下 PowerShell 指令以已啟用虛擬環境為前提。

### 3. 套件管理

| 用途 | 指令 |
| --- | --- |
| 更新 pip | `python -m pip install --upgrade pip` |
| 安裝本專案依賴 | `python -m pip install -r requirements.txt` |
| 安裝套件 | `python -m pip install requests` |
| 更新套件 | `python -m pip install --upgrade requests` |
| 移除套件 | `python -m pip uninstall requests` |
| 列出已安裝套件 | `python -m pip list` |
| 查看套件資訊 | `python -m pip show requests` |
| 列出可更新套件 | `python -m pip list --outdated` |
| 檢查套件相依衝突 | `python -m pip check` |
| 查看目前環境的套件版本清單 | `python -m pip freeze` |

匯出套件版本時明確指定 UTF-8，保留原有需求檔：

```powershell
python -m pip freeze | Set-Content -Encoding utf8 requirements.freeze.txt
```

需要以目前環境覆寫專案需求檔時：

```powershell
python -m pip freeze | Set-Content -Encoding utf8 requirements.txt
```

### 4. 執行、除錯與工具

| 用途 | 指令 |
| --- | --- |
| 進入互動模式 | `python` |
| 執行一行程式 | `python -c "print('Hello, Python')"` |
| 執行後保留互動模式 | `python -i info.py` |
| 執行時不產生 `.pyc` | `python -B info.py` |
| 即時輸出，不緩衝標準輸出 | `python -u info.py` |
| 使用內建除錯器 | `python -m pdb info.py` |
| 檢查語法並產生位元組碼，不執行腳本 | `python -m py_compile migrate.py leave.py` |
| 查看模組說明 | `python -m pydoc json` |
| 驗證並格式化顯示 JSON | `python -m json.tool conf/config.json` |

互動模式輸入 `exit()` 離開；除錯器可用 `n` 執行下一行、`s` 進入函式、`c` 繼續、`p 變數名稱` 查看值、`q` 離開。

### 5. Flyday 操作與測試

在專案根目錄執行，依需要選擇單一指令：

| 用途 | 指令 |
| --- | --- |
| 查詢目前專案工時 | `python info.py` |
| 記錄請假 | `python leave.py` |
| 產生排程並寫入累積紀錄 | `python migrate.py` |
| 重算專案剩餘工時與優先級 | `python repair.py` |
| 備份並撤回最大日期的全部紀錄 | `python undo.py` |
| 執行既有請假測試 | `python test_leave.py` |

若其他專案使用 `unittest` 且將測試放在 `tests/`，可使用：

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

### 6. 打包 Windows 執行檔

在專案根目錄、已啟用 Windows 虛擬環境後執行：

```powershell
python -m pip install -r requirements.txt
python setup.py build
```

本專案使用 `cx_Freeze`，輸出位置由 `setup.py` 設定為 `dist/flyday/`。Windows 執行檔在 Windows 環境建置；cx_Freeze 依建置平台產生該平台的執行檔。[cx_Freeze 官方說明](https://cx-freeze.readthedocs.io/en/6.12.0/faq.html)

切換到輸出目錄後，可依需要執行打包的指令：

```powershell
Set-Location .\dist\flyday
```

| 用途 | 指令 |
| --- | --- |
| 查詢工時 | `.\info.exe` |
| 記錄請假 | `.\leave.exe` |
| 產生排程 | `.\migrate.exe` |
| 重算專案狀態 | `.\repair.exe` |
| 撤回最大日期的紀錄 | `.\undo.exe` |

執行檔以目前目錄尋找 `conf/`、`csv/` 與 `history/`，因此需在完整輸出目錄內操作。

## Cmder

### 1. 進入專案與檢查 Python

以下使用 Cmder 的 CMD／Clink 分頁，路徑與啟用指令採用 CMD 語法：

```bat
cd /d "D:\PY_REPO\flyday"

REM 查看版本與執行檔位置
python --version
where python
python -c "import sys; print(sys.executable)"
```

### 2. 建立、啟用與離開虛擬環境

首次建立：

```bat
python -m venv venv\windows
```

Cmder 每次開啟新終端機後啟用：

```bat
venv\windows\Scripts\activate.bat

REM 確認目前使用虛擬環境內的 Python 與 pip
python --version
python -c "import sys; print(sys.executable)"
python -m pip --version
```

也可直接指定環境內的 Python，例如在 Cmder 執行：

```bat
venv\windows\Scripts\python.exe info.py
```

離開已啟用的環境：

```bat
deactivate
```

以下 Cmder 指令以已啟用虛擬環境為前提。

### 3. 套件管理

| 用途 | 指令 |
| --- | --- |
| 更新 pip | `python -m pip install --upgrade pip` |
| 安裝本專案依賴 | `python -m pip install -r requirements.txt` |
| 安裝套件 | `python -m pip install requests` |
| 更新套件 | `python -m pip install --upgrade requests` |
| 移除套件 | `python -m pip uninstall requests` |
| 列出已安裝套件 | `python -m pip list` |
| 查看套件資訊 | `python -m pip show requests` |
| 列出可更新套件 | `python -m pip list --outdated` |
| 檢查套件相依衝突 | `python -m pip check` |
| 查看目前環境的套件版本清單 | `python -m pip freeze` |

匯出目前環境的套件版本，保留原有需求檔：

```bat
python -m pip freeze > requirements.freeze.txt
```

需要以目前環境覆寫專案需求檔時：

```bat
python -m pip freeze > requirements.txt
```

### 4. 執行、除錯與工具

| 用途 | 指令 |
| --- | --- |
| 進入互動模式 | `python` |
| 執行一行程式 | `python -c "print('Hello, Python')"` |
| 執行後保留互動模式 | `python -i info.py` |
| 執行時不產生 `.pyc` | `python -B info.py` |
| 即時輸出，不緩衝標準輸出 | `python -u info.py` |
| 使用內建除錯器 | `python -m pdb info.py` |
| 檢查語法並產生位元組碼，不執行腳本 | `python -m py_compile migrate.py leave.py` |
| 查看模組說明 | `python -m pydoc json` |
| 驗證並格式化顯示 JSON | `python -m json.tool conf/config.json` |

互動模式輸入 `exit()` 離開；除錯器可用 `n` 執行下一行、`s` 進入函式、`c` 繼續、`p 變數名稱` 查看值、`q` 離開。

### 5. Flyday 操作與測試

在專案根目錄執行，依需要選擇單一指令：

| 用途 | 指令 |
| --- | --- |
| 查詢目前專案工時 | `python info.py` |
| 記錄請假 | `python leave.py` |
| 產生排程並寫入累積紀錄 | `python migrate.py` |
| 重算專案剩餘工時與優先級 | `python repair.py` |
| 備份並撤回最大日期的全部紀錄 | `python undo.py` |
| 執行既有請假測試 | `python test_leave.py` |

若其他專案使用 `unittest` 且將測試放在 `tests/`，可使用：

```bat
python -m unittest discover -s tests -p "test_*.py" -v
```

### 6. 打包 Windows 執行檔

在專案根目錄、已啟用 Windows 虛擬環境後執行：

```bat
python -m pip install -r requirements.txt
python setup.py build
```

本專案使用 `cx_Freeze`，輸出位置由 `setup.py` 設定為 `dist/flyday/`。Windows 執行檔在 Windows 環境建置；cx_Freeze 依建置平台產生該平台的執行檔。[cx_Freeze 官方說明](https://cx-freeze.readthedocs.io/en/6.12.0/faq.html)

切換到輸出目錄後，可依需要執行打包的指令：

```bat
cd /d "D:\PY_REPO\flyday\dist\flyday"
```

| 用途 | 指令 |
| --- | --- |
| 查詢工時 | `info.exe` |
| 記錄請假 | `leave.exe` |
| 產生排程 | `migrate.exe` |
| 重算專案狀態 | `repair.exe` |
| 撤回最大日期的紀錄 | `undo.exe` |

執行檔以目前目錄尋找 `conf/`、`csv/` 與 `history/`，因此需在完整輸出目錄內操作。
