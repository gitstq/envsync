<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/python-3.8+-yellow.svg" alt="Python">
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <a href="README.md">简体中文</a> | <a href="README_EN.md">English</a> | <a href="README_TW.md">繁體中文</a>
</p>

<h1 align="center">🔐 EnvSync</h1>

<p align="center">
  <strong>輕量級安全的環境變數同步管理CLI工具</strong>
</p>

<p align="center">
  一款跨平台的命令列工具，用於安全管理、同步和組織您的環境變數。<br>
  支援 AES-256-GCM 加密、多環境管理、團隊協作共享。
</p>

---

## 🎉 專案介紹

**EnvSync** 是一款專為開發者設計的環境變數管理工具，解決了以下痛點：

- 🔐 **安全儲存**：使用 AES-256-GCM 加密演算法保護敏感資訊
- 🔄 **智慧同步**：支援多環境（dev/staging/prod）變數管理，衝突自動偵測
- 👥 **團隊協作**：基於公鑰加密的安全共享機制
- 📦 **零依賴**：打包後無需外部依賴，開箱即用
- 🌍 **跨平台**：完美支援 Windows、macOS、Linux

### 💡 設計理念

在日常開發中，我們經常需要在多個專案間管理環境變數，`.env` 檔案散落各處，團隊共享時存在安全風險。EnvSync 旨在提供一個**安全、簡潔、高效**的解決方案，讓環境變數管理變得輕鬆愉快。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔐 **AES-256-GCM 加密** | 軍事級別的加密演算法，確保資料安全 |
| 🌐 **多環境支援** | 輕鬆管理 dev、staging、prod 等多套環境 |
| 📤 **匯入匯出** | 與 `.env` 檔案無縫互操作 |
| 🔄 **智慧同步** | 自動偵測衝突，支援多種解決策略 |
| 🔑 **金鑰管理** | 獨立的加密金鑰管理系統 |
| 📊 **狀態統計** | 直觀展示變數分布和使用情況 |
| 🎨 **精美介面** | 基於 Rich 函式庫的終端美化輸出 |

---

## 🚀 快速開始

### 📋 環境要求

- Python 3.8 或更高版本
- pip 套件管理器

### 📦 安裝

```bash
# 使用 pip 安裝
pip install envsync

# 或從原始碼安裝
git clone https://github.com/gitstq/envsync.git
cd envsync
pip install -e .
```

### 🎯 基本使用

```bash
# 初始化專案
envsync init

# 新增環境變數
envsync add API_KEY "your_secret_key" --env dev --description "開發環境API金鑰"

# 查看所有變數
envsync list

# 查看變數值
envsync list --show-values

# 獲取單一變數
envsync get API_KEY --env dev

# 更新變數
envsync update API_KEY "new_secret_key" --env dev

# 匯出到 .env 檔案
envsync export --output .env --env dev

# 從 .env 檔案匯入
envsync import-file .env --env prod

# 查看狀態
envsync status
```

---

## 📖 詳細使用指南

### 🔑 加密金鑰管理

```bash
# 產生新的加密金鑰
envsync key generate --name my-project

# 列出所有金鑰
envsync key list

# 刪除金鑰
envsync key remove my-project
```

### 🌐 多環境管理

EnvSync 支援在同一個專案中管理多個環境：

```bash
# 開發環境
envsync add DB_URL "localhost:5432" --env dev

# 正式環境
envsync add DB_URL "prod.db.example.com:5432" --env prod

# 按環境篩選查看
envsync list --env dev
envsync list --env prod
```

### 📤 匯入匯出

```bash
# 匯出到 .env 檔案
envsync export -o .env.local --env dev

# 從 .env 檔案匯入（跳過已存在的變數）
envsync import-file .env.example --env staging

# 強制覆蓋已存在的變數
envsync import-file .env.example --env staging --force
```

### 🔄 同步功能

```bash
# 推送到遠端
envsync sync --push

# 從遠端拉取
envsync sync --pull
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 技術架構

```
envsync/
├── cli.py          # 命令列介面 (Click + Rich)
├── core.py         # 核心業務邏輯
├── storage.py      # 資料儲存模型 (Pydantic)
├── crypto.py       # 加密模組 (AES-256-GCM)
└── __init__.py     # 套件初始化
```

### 🎯 技術選型

| 技術 | 選擇原因 |
|------|----------|
| **Click** | Python 最流行的 CLI 框架，API 簡潔優雅 |
| **Rich** | 終端美化輸出，提升使用者體驗 |
| **Pydantic** | 資料驗證和序列化，型別安全 |
| **Cryptography** | 業界標準加密函式庫，安全可靠 |

### 📅 後續迭代計劃

- [ ] 雲端同步支援（S3、GCS、Azure Blob）
- [ ] Web UI 管理介面
- [ ] VS Code 擴充功能
- [ ] 團隊協作功能增強
- [ ] 變數版本歷史
- [ ] 稽核日誌

---

## 📦 打包與部署指南

### 建構可執行檔

```bash
# 安裝打包工具
pip install pyinstaller

# 建構 Windows 可執行檔
pyinstaller --onefile --name envsync src/envsync/cli.py

# 建構 macOS/Linux 可執行檔
pyinstaller --onefile --name envsync src/envsync/cli.py
```

### 發布到 PyPI

```bash
# 安裝建構工具
pip install build twine

# 建構
python -m build

# 上傳到 PyPI
twine upload dist/*
```

---

## 🤝 貢獻指南

我們歡迎所有形式的貢獻！

### 如何貢獻

1. 🍴 Fork 本儲存庫
2. 🌿 建立功能分支 (`git checkout -b feature/AmazingFeature`)
3. 💾 提交變更 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 📤 推送到分支 (`git push origin feature/AmazingFeature`)
5. 🎉 開啟 Pull Request

### 提交規範

請遵循 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

- `feat:` 新功能
- `fix:` 修復 Bug
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具相關

---

## 📄 開源授權說明

本專案採用 **MIT License** 開源授權。

```
MIT License

Copyright (c) 2026 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

<p align="center">
  ⭐ 如果這個專案對您有幫助，請給一個 Star！
</p>
