@echo off
chcp 65001 >nul
REM MIUI系统更新管理器 v1.0

echo.
echo ========================================
echo     MIUI系统更新管理器 v1.0
echo ========================================
echo.
echo 请选择要执行的操作：
echo.
echo 1. 查看系统更新应用信息
echo 2. 禁用系统更新应用（推荐）
echo 3. 启用系统更新应用
echo 4. 禁用通知权限
echo 5. 禁用开机自启动
echo 6. 完全卸载系统更新
echo 7. 恢复系统更新应用
echo 8. 检查当前状态
echo 0. 退出
echo.

set /p choice=请输入选项（0-8）：

if "%choice%"=="1" goto info
if "%choice%"=="2" goto disable
if "%choice%"=="3" goto enable
if "%choice%"=="4" goto disable_notify
if "%choice%"=="5" goto disable_autostart
if "%choice%"=="6" goto uninstall
if "%choice%"=="7" goto restore
if "%choice%"=="8" goto status
if "%choice%"=="0" goto end

echo 无效选项，请重新运行脚本！
pause
exit /b

:info
echo.
echo 正在检查设备连接状态...
adb devices
echo.
echo 系统更新应用信息：
echo ===========================
adb shell dumpsys package com.android.updater | findstr "versionName"
adb shell dumpsys package com.android.updater | findstr "enabled"
adb shell dumpsys package com.android.updater | findstr "permission"
pause
goto end

:disable
echo.
echo 正在安全禁用系统更新应用...
echo 步骤1：禁用应用本身
adb shell pm disable-user --user 0 com.android.updater
echo 步骤2：禁用通知权限
adb shell pm revoke com.android.updater android.permission.POST_NOTIFICATIONS 2>nul
echo 步骤3：强制停止应用
adb shell am force-stop com.android.updater
echo.
echo 系统更新应用已成功禁用！
pause
goto end

:enable
echo.
echo 正在启用系统更新应用...
adb shell pm enable com.android.updater
echo 系统更新应用已启用！
pause
goto end

:disable_notify
echo.
echo 正在禁用通知权限...
adb shell pm revoke com.android.updater android.permission.POST_NOTIFICATIONS 2>nul
if %errorlevel%==0 (
    echo 通知权限已禁用！
) else (
    echo 通知权限可能已被禁用或系统限制此操作。
)
pause
goto end

:disable_autostart
echo.
echo 正在禁用开机自启动...
echo 注意：某些系统版本可能限制此操作...
adb shell pm disable com.android.updater/com.android.updater.UpdaterReceiver 2>nul
if %errorlevel%==0 (
    echo 开机自启动已禁用！
) else (
    echo 无法禁用开机自启动，系统限制了此操作。
    echo 建议：使用安全禁用模式来达到类似效果。
)
pause
goto end

:uninstall
echo.
echo 警告：此操作将完全卸载系统更新应用！
echo 按任意键继续，或关闭窗口取消...
pause > nul
echo.
echo 正在备份应用...
adb shell pm path com.android.updater
adb pull /system/priv-app/Updater/Updater.apk ./updater_backup.apk 2>nul
echo 正在卸载...
adb shell pm uninstall -k --user 0 com.android.updater
echo 卸载完成！
pause
goto end

:restore
echo.
echo 正在恢复系统更新应用...
echo 如果备份文件存在，将尝试恢复...
if exist "updater_backup.apk" (
    echo 发现备份文件，正在恢复...
    adb install -r updater_backup.apk
) else (
    echo 未找到备份文件，尝试启用已禁用的应用...
    adb shell pm enable com.android.updater
)
echo 恢复完成！
pause
goto end

:status
echo.
echo 当前系统更新应用状态：
echo ===========================
echo 设备连接状态：
adb devices
echo.
echo 应用状态：
adb shell pm list packages -d | findstr updater >nul
if %errorlevel%==0 (
    echo [状态] 系统更新应用已被禁用
) else (
    echo [状态] 系统更新应用正常运行
)
echo.
echo 运行状态：
adb shell ps | findstr updater >nul
if %errorlevel%==0 (
    echo [进程] 系统更新应用正在运行
) else (
    echo [进程] 系统更新应用未运行
)
pause
goto end

:end
echo.
echo 操作完成，感谢使用MIUI系统更新管理器！
echo.
pause