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
  <strong>A Lightweight, Secure CLI Tool for Environment Variable Management</strong>
</p>

<p align="center">
  A cross-platform command-line tool for securely managing, syncing, and organizing your environment variables.<br>
  Features AES-256-GCM encryption, multi-environment support, and team collaboration.
</p>

---

## 🎉 Introduction

**EnvSync** is an environment variable management tool designed for developers, solving these common pain points:

- 🔐 **Secure Storage**: Protect sensitive information with AES-256-GCM encryption
- 🔄 **Smart Sync**: Multi-environment (dev/staging/prod) variable management with automatic conflict detection
- 👥 **Team Collaboration**: Secure sharing mechanism based on public key encryption
- 📦 **Zero Dependencies**: No external dependencies after packaging, works out of the box
- 🌍 **Cross-Platform**: Full support for Windows, macOS, and Linux

### 💡 Design Philosophy

In daily development, we often need to manage environment variables across multiple projects. `.env` files are scattered everywhere, and team sharing poses security risks. EnvSync aims to provide a **secure, simple, and efficient** solution to make environment variable management a breeze.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🔐 **AES-256-GCM Encryption** | Military-grade encryption algorithm to ensure data security |
| 🌐 **Multi-Environment Support** | Easily manage dev, staging, prod, and more |
| 📤 **Import/Export** | Seamless interoperability with `.env` files |
| 🔄 **Smart Sync** | Automatic conflict detection with multiple resolution strategies |
| 🔑 **Key Management** | Independent encryption key management system |
| 📊 **Status Statistics** | Intuitive display of variable distribution and usage |
| 🎨 **Beautiful Interface** | Terminal beautification based on Rich library |

---

## 🚀 Quick Start

### 📋 Requirements

- Python 3.8 or higher
- pip package manager

### 📦 Installation

```bash
# Install with pip
pip install envsync

# Or install from source
git clone https://github.com/gitstq/envsync.git
cd envsync
pip install -e .
```

### 🎯 Basic Usage

```bash
# Initialize project
envsync init

# Add environment variable
envsync add API_KEY "your_secret_key" --env dev --description "Development API key"

# List all variables
envsync list

# Show variable values
envsync list --show-values

# Get a single variable
envsync get API_KEY --env dev

# Update variable
envsync update API_KEY "new_secret_key" --env dev

# Export to .env file
envsync export --output .env --env dev

# Import from .env file
envsync import-file .env --env prod

# View status
envsync status
```

---

## 📖 Detailed Usage Guide

### 🔑 Encryption Key Management

```bash
# Generate a new encryption key
envsync key generate --name my-project

# List all keys
envsync key list

# Remove a key
envsync key remove my-project
```

### 🌐 Multi-Environment Management

EnvSync supports managing multiple environments within the same project:

```bash
# Development environment
envsync add DB_URL "localhost:5432" --env dev

# Production environment
envsync add DB_URL "prod.db.example.com:5432" --env prod

# Filter by environment
envsync list --env dev
envsync list --env prod
```

### 📤 Import/Export

```bash
# Export to .env file
envsync export -o .env.local --env dev

# Import from .env file (skip existing variables)
envsync import-file .env.example --env staging

# Force overwrite existing variables
envsync import-file .env.example --env staging --force
```

### 🔄 Sync Features

```bash
# Push to remote
envsync sync --push

# Pull from remote
envsync sync --pull
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Technical Architecture

```
envsync/
├── cli.py          # Command Line Interface (Click + Rich)
├── core.py         # Core Business Logic
├── storage.py      # Data Storage Models (Pydantic)
├── crypto.py       # Encryption Module (AES-256-GCM)
└── __init__.py     # Package Initialization
```

### 🎯 Technology Choices

| Technology | Reason for Choice |
|------------|-------------------|
| **Click** | Python's most popular CLI framework, clean and elegant API |
| **Rich** | Terminal beautification for enhanced user experience |
| **Pydantic** | Data validation and serialization, type-safe |
| **Cryptography** | Industry-standard encryption library, secure and reliable |

### 📅 Future Roadmap

- [ ] Cloud sync support (S3, GCS, Azure Blob)
- [ ] Web UI management interface
- [ ] VS Code extension
- [ ] Enhanced team collaboration features
- [ ] Variable version history
- [ ] Audit logs

---

## 📦 Packaging & Deployment Guide

### Building Executables

```bash
# Install packaging tool
pip install pyinstaller

# Build Windows executable
pyinstaller --onefile --name envsync src/envsync/cli.py

# Build macOS/Linux executable
pyinstaller --onefile --name envsync src/envsync/cli.py
```

### Publishing to PyPI

```bash
# Install build tools
pip install build twine

# Build
python -m build

# Upload to PyPI
twine upload dist/*
```

---

## 🤝 Contributing Guide

We welcome all forms of contributions!

### How to Contribute

1. 🍴 Fork this repository
2. 🌿 Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit your changes (`git commit -m 'feat: Add some AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🎉 Open a Pull Request

### Commit Convention

Please follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related
- `chore:` Build/tool related

---

## 📄 License

This project is licensed under the **MIT License**.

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
  ⭐ If this project helps you, please give it a Star!
</p>
