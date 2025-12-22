#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MIUI系统更新管理器 - 安装配置脚本
功能：自动配置ADB环境和依赖
作者：AI助手
版本：1.0
"""

import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil
from pathlib import Path

class MIUISetupManager:
    def __init__(self):
        self.adb_url = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
        self.setup_dir = Path("setup")
        self.adb_dir = Path("adb-tools")
        
    def print_header(self):
        """打印标题信息"""
        print("=" * 60)
        print("MIUI系统更新管理器 - 安装配置工具")
        print("=" * 60)
        print()
        
    def check_python_version(self):
        """检查Python版本"""
        print("正在检查Python版本...")
        version = sys.version_info
        if version.major >= 3 and version.minor >= 6:
            print(f"✓ Python版本符合要求: {version.major}.{version.minor}.{version.micro}")
            return True
        else:
            print(f"✗ Python版本过低: {version.major}.{version.minor}.{version.micro}")
            print("需要Python 3.6或更高版本")
            return False
            
    def check_windows_version(self):
        """检查Windows版本"""
        print("正在检查Windows版本...")
        if os.name == 'nt':
            version = sys.getwindowsversion()
            if version.major >= 10:
                print(f"✓ Windows版本符合要求: {version.major}.{version.minor}")
                return True
            else:
                print(f"⚠ Windows版本较低: {version.major}.{version.minor}")
                print("建议升级到Windows 10或更高版本")
                return True  # 仍然允许安装
        else:
            print("✗ 当前系统不是Windows")
            return False
            
    def download_adb_tools(self):
        """下载ADB工具"""
        print("正在下载ADB工具...")
        try:
            # 创建下载目录
            self.setup_dir.mkdir(exist_ok=True)
            
            # 下载文件
            zip_path = self.setup_dir / "platform-tools.zip"
            print(f"下载地址: {self.adb_url}")
            
            urllib.request.urlretrieve(self.adb_url, zip_path)
            
            if zip_path.exists():
                print("✓ ADB工具下载完成")
                return True
            else:
                print("✗ ADB工具下载失败")
                return False
                
        except Exception as e:
            print(f"✗ 下载失败: {e}")
            return False
            
    def extract_adb_tools(self):
        """解压ADB工具"""
        print("正在解压ADB工具...")
        try:
            zip_path = self.setup_dir / "platform-tools.zip"
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.setup_dir)
                
            # 移动到adb-tools目录
            extracted_dir = self.setup_dir / "platform-tools"
            if extracted_dir.exists():
                if self.adb_dir.exists():
                    shutil.rmtree(self.adb_dir)
                shutil.move(str(extracted_dir), str(self.adb_dir))
                
            print("✓ ADB工具解压完成")
            return True
            
        except Exception as e:
            print(f"✗ 解压失败: {e}")
            return False
            
    def setup_environment_variables(self):
        """设置环境变量"""
        print("正在配置环境变量...")
        try:
            adb_path = self.adb_dir.absolute()
            
            # 添加到系统PATH
            import winreg
            
            # 打开注册表
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                               r"Environment", 0, winreg.KEY_ALL_ACCESS)
            
            # 获取当前PATH
            try:
                current_path, _ = winreg.QueryValueEx(key, "PATH")
            except:
                current_path = ""
                
            # 添加ADB路径
            if str(adb_path) not in current_path:
                new_path = current_path + ";" + str(adb_path)
                winreg.SetValueEx(key, "PATH", 0, winreg.REG_EXPAND_SZ, new_path)
                
            winreg.CloseKey(key)
            
            print("✓ 环境变量配置完成")
            print("  注意: 可能需要重启命令行或电脑才能生效")
            return True
            
        except Exception as e:
            print(f"⚠ 环境变量配置失败: {e}")
            print("  您可以手动将以下路径添加到系统PATH:")
            print(f"  {adb_path}")
            return True  # 不中断安装
            
    def verify_adb_installation(self):
        """验证ADB安装"""
        print("正在验证ADB安装...")
        try:
            # 尝试运行ADB
            result = subprocess.run([str(self.adb_dir / "adb.exe"), "version"],
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✓ ADB安装验证通过")
                print(f"版本信息: {result.stdout.split('\\n')[0]}")
                return True
            else:
                print("✗ ADB安装验证失败")
                return False
                
        except Exception as e:
            print(f"✗ 验证失败: {e}")
            return False
            
    def create_shortcuts(self):
        """创建快捷方式"""
        print("正在创建快捷方式...")
        try:
            # 创建桌面快捷方式
            desktop = Path.home() / "Desktop"
            
            # 批处理文件快捷方式
            batch_shortcut = desktop / "MIUI系统更新管理器.bat"
            with open(batch_shortcut, "w", encoding='utf-8') as f:
                f.write(f'@echo off\ncd /d "%~dp0"\nstart miui_updater_manager.bat')
                
            # Python GUI快捷方式
            gui_shortcut = desktop / "MIUI系统更新管理器(GUI).bat"
            with open(gui_shortcut, "w", encoding='utf-8') as f:
                f.write(f'@echo off\ncd /d "%~dp0"\npython miui_updater_gui.py')
                
            print("✓ 快捷方式创建完成")
            return True
            
        except Exception as e:
            print(f"⚠ 快捷方式创建失败: {e}")
            return True  # 不中断安装
            
    def install_python_dependencies(self):
        """安装Python依赖"""
        print("正在检查Python依赖...")
        try:
            # 检查必要的模块
            required_modules = ['tkinter']
            missing_modules = []
            
            for module in required_modules:
                try:
                    __import__(module)
                except ImportError:
                    missing_modules.append(module)
                    
            if missing_modules:
                print(f"⚠ 缺少模块: {', '.join(missing_modules)}")
                print("  这些模块通常是Python标准库的一部分")
                print("  如果GUI版本无法运行，请使用批处理版本")
            else:
                print("✓ Python依赖检查通过")
                
            return True
            
        except Exception as e:
            print(f"⚠ 依赖检查失败: {e}")
            return True  # 不中断安装
            
    def create_config_file(self):
        """创建配置文件"""
        print("正在创建配置文件...")
        try:
            # 使用相对路径，避免暴露系统路径信息
            config_content = """# MIUI系统更新管理器配置文件
# 生成时间: {timestamp}

[ADB]
# ADB工具路径（相对路径）
adb_path = adb-tools

[APP]
package_name = com.android.updater
backup_file = updater_backup.apk
log_file = miui_updater_manager.log

[SETTINGS]
auto_backup = true
show_notifications = false
auto_refresh = true
""".format(
                timestamp=time.strftime("%Y-%m-%d %H:%M:%S")
            )
            
            with open("config.ini", "w", encoding="utf-8") as f:
                f.write(config_content)
                
            print("✓ 配置文件创建完成")
            return True
            
        except Exception as e:
            print(f"⚠ 配置文件创建失败: {e}")
            return True  # 不中断安装
            
    def run_installation(self):
        """运行完整安装流程"""
        self.print_header()
        
        print("开始安装配置流程...")
        print()
        
        # 步骤1：检查环境
        if not self.check_python_version():
            return False
        if not self.check_windows_version():
            return False
            
        # 步骤2：下载ADB工具
        if not self.download_adb_tools():
            return False
            
        # 步骤3：解压ADB工具
        if not self.extract_adb_tools():
            return False
            
        # 步骤4：配置环境变量
        self.setup_environment_variables()
        
        # 步骤5：验证安装
        if not self.verify_adb_installation():
            return False
            
        # 步骤6：安装依赖
        self.install_python_dependencies()
        
        # 步骤7：创建配置文件
        self.create_config_file()
        
        # 步骤8：创建快捷方式
        self.create_shortcuts()
        
        print()
        print("=" * 60)
        print("安装配置完成！")
        print("=" * 60)
        print()
        print("您现在可以使用以下工具：")
        print("1. 批处理版本: 双击 miui_updater_manager.bat")
        print("2. 图形界面版本: 运行 miui_updater_gui.py")
        print("3. 桌面快捷方式: MIUI系统更新管理器")
        print()
        print("重要提醒：")
        print("- 首次使用前请确保手机已开启USB调试")
        print("- 操作前建议备份重要数据")
        print("- 查看README.md获取详细使用说明")
        print()
        
        return True
        
    def cleanup(self):
        """清理临时文件"""
        print("正在清理临时文件...")
        try:
            if self.setup_dir.exists():
                shutil.rmtree(self.setup_dir)
            print("✓ 清理完成")
        except Exception as e:
            print(f"⚠ 清理失败: {e}")

def main():
    """主函数"""
    import time
    
    setup_manager = MIUISetupManager()
    
    try:
        if setup_manager.run_installation():
            input("\n按回车键退出...")
        else:
            input("\n安装失败，按回车键退出...")
    except KeyboardInterrupt:
        print("\n\n用户取消安装")
        input("按回车键退出...")
    except Exception as e:
        print(f"\n安装过程出错: {e}")
        input("按回车键退出...")
    finally:
        setup_manager.cleanup()

if __name__ == "__main__":
    main()