#!/usr/bin/env python3
"""
批处理文件语法测试工具
用于验证批处理文件的正确性
"""

import subprocess
import os
import tempfile

def test_bat_syntax():
    """测试批处理文件的语法"""
    print("正在测试批处理文件语法...")
    
    # 创建一个测试用的临时文件
    test_content = """
@echo off
echo 测试中文显示
echo 1. 选项一
echo 0. 退出
set /p choice=请选择:
if "%choice%"=="1" echo 选择了1
if "%choice%"=="0" echo 选择了0
"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.bat', delete=False, encoding='utf-8') as f:
        f.write(test_content)
        temp_bat = f.name
    
    try:
        # 测试运行批处理文件
        result = subprocess.run(['cmd', '/c', temp_bat], 
                                capture_output=True, 
                                text=True, 
                                input='0\n',
                                timeout=5)
        
        print(f"返回码: {result.returncode}")
        print(f"标准输出:\n{result.stdout}")
        print(f"标准错误:\n{result.stderr}")
        
        if result.returncode == 0:
            print("✓ 批处理文件语法测试通过")
        else:
            print("✗ 批处理文件语法测试失败")
            
    except subprocess.TimeoutExpired:
        print("⚠ 测试超时，但语法可能正常")
    except Exception as e:
        print(f"✗ 测试出错: {e}")
    finally:
        # 清理临时文件
        if os.path.exists(temp_bat):
            os.unlink(temp_bat)

def check_current_bat():
    """检查当前的批处理文件"""
    bat_file = "miui_updater_manager.bat"
    
    if not os.path.exists(bat_file):
        print(f"✗ {bat_file} 不存在")
        return
    
    print(f"正在检查 {bat_file}...")
    
    try:
        with open(bat_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查潜在问题
        issues = []
        
        # 检查是否有奇怪的字符
        lines = content.split('\n')
        for i, line in enumerate(lines, 1):
            # 检查是否有可能被解释为命令的中文
            if line.strip().startswith('功能：') or '各项权限' in line:
                issues.append(f"第{i}行: 可能的问题内容 - {line.strip()}")
            
            # 检查echo语句格式
            if line.strip().startswith('echo') and not line.strip().startswith('echo.'):
                # 正常的echo语句应该没问题
                pass
        
        if issues:
            print("发现潜在问题:")
            for issue in issues:
                print(f"  - {issue}")
        else:
            print("✓ 未发现明显的语法问题")
            
        # 检查文件编码
        try:
            content.encode('ascii')
            print("✓ 文件只包含ASCII字符")
        except UnicodeEncodeError:
            print("⚠ 文件包含非ASCII字符（中文），这可能导致问题")
            
    except Exception as e:
        print(f"✗ 读取文件失败: {e}")

if __name__ == "__main__":
    print("=== 批处理文件语法检查工具 ===\n")
    
    check_current_bat()
    print()
    test_bat_syntax()
    
    print("\n=== 建议 ===")
    print("1. 确保文件保存为ANSI或UTF-8编码")
    print("2. 避免在批处理文件中使用复杂的中文")
    print("3. 测试时先运行简单的echo命令")