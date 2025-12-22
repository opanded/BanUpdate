#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import threading
import time
import os
import sys

class MIUIUpdaterManager:
    def __init__(self, root):
        self.root = root
        self.root.title("MIUI系统更新管理器 v1.0")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        
        # 设置样式
        self.setup_style()
        
        # 创建界面
        self.create_widgets()
        
        # 检查ADB环境
        self.check_adb_environment()
        
        # 日志文件
        self.log_file = "miui_updater_manager.log"
        
    def setup_style(self):
        """设置界面样式"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # 自定义样式
        style.configure('TButton', padding=5, font=('微软雅黑', 10))
        style.configure('TLabel', font=('微软雅黑', 10))
        style.configure('Header.TLabel', font=('微软雅黑', 12, 'bold'))
        style.configure('Status.TLabel', font=('微软雅黑', 9))
        
    def create_widgets(self):
        """创建界面组件"""
        # 标题区域
        title_frame = ttk.Frame(self.root, padding="10")
        title_frame.pack(fill=tk.X)
        
        ttk.Label(title_frame, text="MIUI系统更新管理器", 
                 style='Header.TLabel').pack(side=tk.LEFT)
        
        # 状态区域
        status_frame = ttk.LabelFrame(self.root, text="设备状态", padding="10")
        status_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.status_label = ttk.Label(status_frame, text="正在检测设备...", 
                                      style='Status.TLabel')
        self.status_label.pack(side=tk.LEFT)
        
        self.refresh_btn = ttk.Button(status_frame, text="刷新状态", 
                                     command=self.refresh_status)
        self.refresh_btn.pack(side=tk.RIGHT)
        
        # 操作按钮区域
        button_frame = ttk.LabelFrame(self.root, text="操作选项", padding="10")
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # 创建操作按钮
        buttons = [
            ("查看应用信息", self.show_app_info, "info"),
            ("安全禁用系统更新", self.safe_disable, "warning"),
            ("启用系统更新", self.enable_app, "normal"),
            ("禁用通知权限", self.disable_notifications, "normal"),
            ("禁用开机自启动", self.disable_autostart, "normal"),
            ("完全卸载", self.uninstall_app, "danger"),
            ("恢复系统更新", self.restore_app, "normal"),
            ("检查状态", self.check_status, "info")
        ]
        
        # 按钮颜色配置
        colors = {
            "info": "#17a2b8",
            "warning": "#ffc107", 
            "normal": "#28a745",
            "danger": "#dc3545"
        }
        
        # 布局按钮
        for i, (text, command, btn_type) in enumerate(buttons):
            row = i // 2
            col = i % 2
            
            btn = tk.Button(button_frame, text=text, command=command,
                           bg=colors[btn_type], fg="white", 
                           font=('微软雅黑', 10), padx=20, pady=10)
            btn.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
        # 配置网格权重
        for i in range(4):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(2):
            button_frame.grid_columnconfigure(i, weight=1)
            
        # 日志区域
        log_frame = ttk.LabelFrame(self.root, text="操作日志", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, 
                                                 font=('Consolas', 9))
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # 底部按钮
        bottom_frame = ttk.Frame(self.root, padding="10")
        bottom_frame.pack(fill=tk.X)
        
        ttk.Button(bottom_frame, text="清空日志", 
                  command=self.clear_log).pack(side=tk.LEFT)
        ttk.Button(bottom_frame, text="保存日志", 
                  command=self.save_log).pack(side=tk.LEFT, padx=5)
        ttk.Button(bottom_frame, text="退出", 
                  command=self.root.quit).pack(side=tk.RIGHT)
        
    def log(self, message):
        """记录日志"""
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_message)
        self.log_text.see(tk.END)
        
        # 同时写入文件
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(log_message)
        except Exception as e:
            self.log(f"日志写入失败: {e}")
            
    def run_command(self, command, show_output=True):
        """执行ADB命令"""
        try:
            self.log(f"执行命令: {command}")
            result = subprocess.run(command, shell=True, capture_output=True, 
                                  text=True, encoding='utf-8')
            
            if show_output:
                if result.stdout:
                    self.log(f"输出: {result.stdout}")
                if result.stderr:
                    self.log(f"错误: {result.stderr}")
                    
            return result.returncode == 0, result.stdout, result.stderr
            
        except Exception as e:
            self.log(f"命令执行失败: {e}")
            return False, "", str(e)
            
    def check_adb_environment(self):
        """检查ADB环境"""
        def check():
            success, stdout, stderr = self.run_command("adb version", False)
            if success:
                self.log("ADB环境检测通过")
                self.refresh_status()
            else:
                self.log("ADB环境检测失败，请确保已安装ADB工具")
                messagebox.showerror("错误", "未检测到ADB环境，请先安装ADB工具！")
                
        threading.Thread(target=check, daemon=True).start()
        
    def refresh_status(self):
        """刷新设备状态"""
        def refresh():
            success, stdout, stderr = self.run_command("adb devices", False)
            if success and "device" in stdout:
                devices = [line for line in stdout.split('\n') if '\tdevice' in line]
                if devices:
                    device_info = devices[0].split('\t')[0]
                    self.status_label.config(text=f"设备已连接: {device_info}")
                    self.log("设备连接正常")
                else:
                    self.status_label.config(text="未检测到设备")
                    self.log("未检测到连接的设备")
            else:
                self.status_label.config(text="设备未连接或ADB服务异常")
                self.log("设备连接失败")
                
        threading.Thread(target=refresh, daemon=True).start()
        
    def show_app_info(self):
        """显示应用信息"""
        def show_info():
            self.log("正在获取系统更新应用信息...")
            
            # 获取基本信息
            success, stdout, stderr = self.run_command(
                "adb shell dumpsys package com.android.updater"
            )
            
            if success:
                # 提取关键信息
                lines = stdout.split('\n')
                info_lines = []
                for line in lines:
                    if any(keyword in line.lower() for keyword in 
                           ['versionname', 'enabled', 'permission', 'path']):
                        info_lines.append(line.strip())
                        
                if info_lines:
                    self.log("应用信息获取完成:")
                    for info in info_lines:
                        self.log(f"  {info}")
                else:
                    self.log("未找到相关应用信息")
            else:
                self.log("获取应用信息失败")
                
        threading.Thread(target=show_info, daemon=True).start()
        
    def safe_disable(self):
        """安全禁用系统更新"""
        if messagebox.askyesno("确认", "确定要安全禁用系统更新应用吗？\n\n此操作可以安全恢复。"):
            def disable():
                self.log("开始安全禁用系统更新应用...")
                
                # 步骤1：禁用应用
                self.log("步骤1: 禁用应用本身...")
                success1, _, _ = self.run_command(
                    "adb shell pm disable-user --user 0 com.android.updater"
                )
                
                # 步骤2：禁用通知
                self.log("步骤2: 禁用通知权限...")
                success2, _, _ = self.run_command(
                    "adb shell pm revoke com.android.updater android.permission.POST_NOTIFICATIONS"
                )
                
                # 步骤3：强制停止
                self.log("步骤3: 强制停止应用...")
                success3, _, _ = self.run_command(
                    "adb shell am force-stop com.android.updater"
                )
                
                if success1 and success2 and success3:
                    self.log("安全禁用完成！")
                    messagebox.showinfo("成功", "系统更新应用已安全禁用！")
                else:
                    self.log("禁用过程中出现错误")
                    messagebox.showwarning("警告", "禁用过程中出现错误，请查看日志")
                    
            threading.Thread(target=disable, daemon=True).start()
            
    def enable_app(self):
        """启用系统更新应用"""
        def enable():
            self.log("正在启用系统更新应用...")
            success, _, _ = self.run_command(
                "adb shell pm enable com.android.updater"
            )
            
            if success:
                self.log("系统更新应用已启用")
                messagebox.showinfo("成功", "系统更新应用已启用！")
            else:
                self.log("启用失败")
                messagebox.showerror("错误", "启用失败，请查看日志")
                
        threading.Thread(target=enable, daemon=True).start()
        
    def disable_notifications(self):
        """禁用通知权限"""
        def disable():
            self.log("正在禁用通知权限...")
            success, stdout, stderr = self.run_command(
                "adb shell pm revoke com.android.updater android.permission.POST_NOTIFICATIONS"
            )
            
            if success:
                self.log("通知权限已禁用")
                messagebox.showinfo("成功", "通知权限已禁用！")
            else:
                self.log("禁用通知权限失败（权限可能已被禁用）")
                messagebox.showwarning("警告", "禁用通知权限失败\n权限可能已被禁用或系统限制")
                
        threading.Thread(target=disable, daemon=True).start()
        
    def disable_autostart(self):
        """禁用开机自启动"""
        def disable():
            self.log("正在禁用开机自启动...")
            self.log("注意：某些系统版本可能限制此操作，建议在安全模式下尝试")
            
            success, stdout, stderr = self.run_command(
                "adb shell pm disable com.android.updater/com.android.updater.UpdaterReceiver"
            )
            
            if success:
                self.log("开机自启动已禁用")
                messagebox.showinfo("成功", "开机自启动已禁用！")
            else:
                self.log("禁用开机自启动失败（系统可能限制此操作）")
                if "SecurityException" in stderr:
                    self.log("系统限制：Shell无法更改组件状态")
                messagebox.showwarning("警告", "禁用开机自启动失败\n某些系统版本限制此操作，建议重启到安全模式后重试")
                
        threading.Thread(target=disable, daemon=True).start()
        
    def uninstall_app(self):
        """完全卸载系统更新应用"""
        if messagebox.askyesno("警告", "确定要完全卸载系统更新应用吗？\n\n此操作将完全移除应用，请确保已备份！"):
            def uninstall():
                self.log("开始卸载系统更新应用...")
                
                # 备份应用
                self.log("正在备份应用...")
                self.run_command(
                    "adb pull /system/priv-app/Updater/Updater.apk ./updater_backup.apk",
                    show_output=False
                )
                
                # 卸载应用
                self.log("正在卸载应用...")
                success, _, _ = self.run_command(
                    "adb shell pm uninstall -k --user 0 com.android.updater"
                )
                
                if success:
                    self.log("卸载完成")
                    messagebox.showinfo("成功", "系统更新应用已卸载！")
                else:
                    self.log("卸载失败")
                    messagebox.showerror("错误", "卸载失败，请查看日志")
                    
            threading.Thread(target=uninstall, daemon=True).start()
            
    def restore_app(self):
        """恢复系统更新应用"""
        def restore():
            self.log("正在恢复系统更新应用...")
            
            # 检查备份文件
            if os.path.exists("updater_backup.apk"):
                self.log("发现备份文件，正在恢复...")
                success, _, _ = self.run_command(
                    "adb install -r updater_backup.apk"
                )
            else:
                self.log("未找到备份文件，尝试启用已禁用的应用...")
                success, _, _ = self.run_command(
                    "adb shell pm enable com.android.updater"
                )
            
            if success:
                self.log("恢复完成")
                messagebox.showinfo("成功", "系统更新应用已恢复！")
            else:
                self.log("恢复失败")
                messagebox.showerror("错误", "恢复失败，请查看日志")
                
        threading.Thread(target=restore, daemon=True).start()
        
    def check_status(self):
        """检查应用状态"""
        def check():
            self.log("正在检查系统更新应用状态...")
            
            # 检查是否被禁用
            success, stdout, _ = self.run_command(
                "adb shell pm list packages -d | findstr updater",
                show_output=False
            )
            
            if success and "updater" in stdout:
                self.log("[状态] 系统更新应用已被禁用")
            else:
                self.log("[状态] 系统更新应用正常运行")
            
            # 检查进程状态
            success, stdout, _ = self.run_command(
                "adb shell ps | findstr updater",
                show_output=False
            )
            
            if success and "updater" in stdout:
                self.log("[进程] 系统更新应用正在运行")
            else:
                self.log("[进程] 系统更新应用未运行")
                
        threading.Thread(target=check, daemon=True).start()
        
    def clear_log(self):
        """清空日志"""
        self.log_text.delete(1.0, tk.END)
        self.log("日志已清空")
        
    def save_log(self):
        """保存日志"""
        try:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"miui_updater_log_{timestamp}.txt"
            
            with open(filename, "w", encoding="utf-8") as f:
                f.write(self.log_text.get(1.0, tk.END))
            
            self.log(f"日志已保存到: {filename}")
            messagebox.showinfo("成功", f"日志已保存到: {filename}")
            
        except Exception as e:
            self.log(f"保存日志失败: {e}")
            messagebox.showerror("错误", f"保存日志失败: {e}")

def main():
    """主函数"""
    root = tk.Tk()
    app = MIUIUpdaterManager(root)
    
    # 设置窗口图标（如果有的话）
    try:
        root.iconbitmap(default='icon.ico')
    except:
        pass
    
    root.mainloop()

if __name__ == "__main__":
    main()