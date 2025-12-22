# BanUpdate - MIUI系统更新管理器

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.6%2B-blue)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-blue.svg)](https://www.microsoft.com/windows/)

## 📱 项目简介

BanUpdate 是一个专为小米手机用户设计的系统更新管理工具。通过ADB命令，您可以轻松管理MIUI系统更新应用，包括禁用更新通知、阻止自动下载、关闭自启动等功能，让您的手机使用更加自由和个性化。

## ⚠️ 重要声明

**本工具仅供学习和研究使用，操作前请务必备份重要数据。对系统进行的任何修改都可能导致设备异常，请谨慎操作。**

## ✨ 主要功能

- 🔒 **安全禁用** - 推荐模式，不会完全删除系统应用，可随时恢复
- 🔔 **禁用通知** - 关闭系统更新通知，告别烦人的更新提醒
- 🚀 **禁用自启动** - 阻止系统更新应用开机自动运行
- 🗑️ **完全卸载** - 彻底移除系统更新应用（谨慎使用）
- 📊 **状态查看** - 实时监控应用状态和权限信息
- 💾 **备份恢复** - 完整的备份和恢复机制

## 🎯 适用设备

- **品牌**：小米、Redmi、POCO
- **系统**：MIUI 12/13/14/15 及更高版本
- **Android版本**：Android 9 至 Android 14
- **设备要求**：已解锁USB调试模式

## 🚀 快速开始

### 方法一：一键安装（推荐）

```bash
# 克隆仓库
git clone https://github.com/opanded/BanUpdate.git
cd BanUpdate

# 运行安装脚本
python setup.py
```

### 方法二：手动安装

1. **下载ADB工具**
   ```bash
   # 从Android官网下载platform-tools
   # 解压并添加到系统环境变量
   ```

2. **开启USB调试**
   - 设置 → 关于手机 → 连续点击"MIUI版本"5次
   - 设置 → 更多设置 → 开发者选项 → 开启"USB调试"

3. **运行工具**
   ```bash
   # 批处理版本
   miui_updater_manager.bat
   
   # 或图形界面版本
   python miui_updater_gui.py
   ```

## 📖 详细使用指南

## 使用前准备

### 1. 环境要求
- Windows 10/11 系统
- 已安装ADB工具（Android Debug Bridge）
- 小米手机已开启USB调试模式
- 数据线连接稳定

### 2. 开启USB调试
1. 手机设置 → 关于手机 → 连续点击"MIUI版本"7次开启开发者选项
2. 设置 → 更多设置 → 开发者选项 → 开启"USB调试"
3. 连接电脑时选择"文件传输"模式

### 3. 安装ADB工具
```bash
# 下载ADB工具包
# 推荐从Android官网下载platform-tools
# 解压后添加到系统环境变量PATH中
```

## 功能说明

### 1. 查看系统更新应用信息
显示当前系统更新应用的版本、状态、权限等详细信息。

### 2. 安全禁用系统更新（推荐）
- 禁用应用本身
- 禁用通知权限
- 强制停止应用进程
- 这是最安全的禁用方式，可随时恢复

### 3. 启用系统更新应用
恢复被禁用的系统更新应用。

### 4. 仅禁用通知权限
只关闭系统更新的通知提醒，不影响应用功能。

### 5. 禁用开机自启动
阻止系统更新应用在开机时自动启动。

### 6. 完全卸载系统更新
⚠️ **警告**：此操作将完全移除系统更新应用，操作前会自动创建备份。

### 7. 恢复系统更新应用
从备份文件恢复系统更新应用，或启用已禁用的应用。

### 8. 检查当前状态
显示系统更新应用的完整状态信息。

## 常见问题解决

### 问题1：ADB设备未识别
```bash
# 检查设备连接
adb devices

# 如果设备未列出，尝试：
adb kill-server
adb start-server
adb devices
```

### 问题2：权限不足
```bash
# 确保手机已授权USB调试
# 在手机上确认"允许USB调试"提示

# 尝试重启ADB服务
adb kill-server
adb start-server
```

### 问题3：操作失败
```bash
# 检查应用包名是否正确
adb shell pm list packages | findstr updater

# 检查系统权限
adb shell pm list packages -s | findstr updater
```

## 手动操作命令参考

### 基础命令
```bash
# 检查设备连接
adb devices

# 进入shell模式
adb shell

# 查看所有包名
pm list packages

# 查看系统包名
pm list packages -s
```

### 系统更新应用专用命令
```bash
# 查看应用信息
adb shell dumpsys package com.android.updater

# 查看应用路径
adb shell pm path com.android.updater

# 备份应用
adb pull /system/priv-app/Updater/Updater.apk ./updater_backup.apk

# 安全禁用
adb shell pm disable-user --user 0 com.android.updater

# 完全卸载
adb shell pm uninstall -k --user 0 com.android.updater

# 恢复应用
adb shell pm enable com.android.updater

# 禁用通知
adb shell pm revoke com.android.updater android.permission.POST_NOTIFICATIONS

# 禁用自启动
adb shell pm disable com.android.updater/com.android.updater.UpdaterReceiver
```

## 安全建议

1. **备份数据**：操作前备份重要数据和应用
2. **逐步操作**：建议先尝试安全禁用，再考虑完全卸载
3. **记录状态**：操作前后记录应用状态，便于恢复
4. **官方更新**：定期检查小米官方更新，避免系统漏洞
5. **谨慎卸载**：完全卸载可能影响系统稳定性

## 恢复出厂设置
如果操作后系统异常，可通过以下方式恢复：

1. **恢复单个应用**：
   ```bash
   adb shell pm enable com.android.updater
   ```

2. **恢复系统设置**：
   - 设置 → 更多设置 → 备份和重置 → 恢复出厂设置


## 免责声明

本工具仅供学习和研究使用，使用者需自行承担所有风险。对设备造成的任何损害，开发者不承担任何责任。请在充分了解风险后谨慎操作。