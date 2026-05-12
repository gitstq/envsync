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
  <strong>轻量级安全的环境变量同步管理CLI工具</strong>
</p>

<p align="center">
  一款跨平台的命令行工具，用于安全管理、同步和组织您的环境变量。<br>
  支持 AES-256-GCM 加密、多环境管理、团队协作共享。
</p>

---

## 🎉 项目介绍

**EnvSync** 是一款专为开发者设计的环境变量管理工具，解决了以下痛点：

- 🔐 **安全存储**：使用 AES-256-GCM 加密算法保护敏感信息
- 🔄 **智能同步**：支持多环境（dev/staging/prod）变量管理，冲突自动检测
- 👥 **团队协作**：基于公钥加密的安全共享机制
- 📦 **零依赖**：打包后无需外部依赖，开箱即用
- 🌍 **跨平台**：完美支持 Windows、macOS、Linux

### 💡 设计理念

在日常开发中，我们经常需要在多个项目间管理环境变量，`.env` 文件散落各处，团队共享时存在安全风险。EnvSync 旨在提供一个**安全、简洁、高效**的解决方案，让环境变量管理变得轻松愉快。

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔐 **AES-256-GCM 加密** | 军事级别的加密算法，确保数据安全 |
| 🌐 **多环境支持** | 轻松管理 dev、staging、prod 等多套环境 |
| 📤 **导入导出** | 与 `.env` 文件无缝互操作 |
| 🔄 **智能同步** | 自动检测冲突，支持多种解决策略 |
| 🔑 **密钥管理** | 独立的加密密钥管理系统 |
| 📊 **状态统计** | 直观展示变量分布和使用情况 |
| 🎨 **精美界面** | 基于 Rich 库的终端美化输出 |

---

## 🚀 快速开始

### 📋 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 📦 安装

```bash
# 使用 pip 安装
pip install envsync

# 或从源码安装
git clone https://github.com/gitstq/envsync.git
cd envsync
pip install -e .
```

### 🎯 基本使用

```bash
# 初始化项目
envsync init

# 添加环境变量
envsync add API_KEY "your_secret_key" --env dev --description "开发环境API密钥"

# 查看所有变量
envsync list

# 查看变量值
envsync list --show-values

# 获取单个变量
envsync get API_KEY --env dev

# 更新变量
envsync update API_KEY "new_secret_key" --env dev

# 导出到 .env 文件
envsync export --output .env --env dev

# 从 .env 文件导入
envsync import-file .env --env prod

# 查看状态
envsync status
```

---

## 📖 详细使用指南

### 🔑 加密密钥管理

```bash
# 生成新的加密密钥
envsync key generate --name my-project

# 列出所有密钥
envsync key list

# 删除密钥
envsync key remove my-project
```

### 🌐 多环境管理

EnvSync 支持在同一个项目中管理多个环境：

```bash
# 开发环境
envsync add DB_URL "localhost:5432" --env dev

# 生产环境
envsync add DB_URL "prod.db.example.com:5432" --env prod

# 按环境筛选查看
envsync list --env dev
envsync list --env prod
```

### 📤 导入导出

```bash
# 导出到 .env 文件
envsync export -o .env.local --env dev

# 从 .env 文件导入（跳过已存在的变量）
envsync import-file .env.example --env staging

# 强制覆盖已存在的变量
envsync import-file .env.example --env staging --force
```

### 🔄 同步功能

```bash
# 推送到远程
envsync sync --push

# 从远程拉取
envsync sync --pull
```

---

## 💡 设计思路与迭代规划

### 🏗️ 技术架构

```
envsync/
├── cli.py          # 命令行接口 (Click + Rich)
├── core.py         # 核心业务逻辑
├── storage.py      # 数据存储模型 (Pydantic)
├── crypto.py       # 加密模块 (AES-256-GCM)
└── __init__.py     # 包初始化
```

### 🎯 技术选型

| 技术 | 选择原因 |
|------|----------|
| **Click** | Python 最流行的 CLI 框架，API 简洁优雅 |
| **Rich** | 终端美化输出，提升用户体验 |
| **Pydantic** | 数据验证和序列化，类型安全 |
| **Cryptography** | 行业标准加密库，安全可靠 |

### 📅 后续迭代计划

- [ ] 云端同步支持（S3、GCS、Azure Blob）
- [ ] Web UI 管理界面
- [ ] VS Code 插件
- [ ] 团队协作功能增强
- [ ] 变量版本历史
- [ ] 审计日志

---

## 📦 打包与部署指南

### 构建可执行文件

```bash
# 安装打包工具
pip install pyinstaller

# 构建 Windows 可执行文件
pyinstaller --onefile --name envsync src/envsync/cli.py

# 构建 macOS/Linux 可执行文件
pyinstaller --onefile --name envsync src/envsync/cli.py
```

### 发布到 PyPI

```bash
# 安装构建工具
pip install build twine

# 构建
python -m build

# 上传到 PyPI
twine upload dist/*
```

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 如何贡献

1. 🍴 Fork 本仓库
2. 🌿 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 💾 提交更改 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 📤 推送到分支 (`git push origin feature/AmazingFeature`)
5. 🎉 开启 Pull Request

### 提交规范

请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` 修复 Bug
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

---

## 📄 开源协议说明

本项目采用 **MIT License** 开源协议。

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
  ⭐ 如果这个项目对您有帮助，请给一个 Star！
</p>
