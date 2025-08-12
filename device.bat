@echo off
echo Disconnecting old connections...
adb disconnect
echo disconnected everything

echo Setting up connected device...
adb tcpip 5555
echo restarting in TCP mode port: 5555

echo Waiting for device to initialize...
timeout /T 3 > NUL

:: Get device IP address dynamically from wlan0 interface
FOR /F "tokens=2" %%G IN ('adb shell ip addr show wlan0 ^| find "inet "') DO set ipfull=%%G
FOR /F "tokens=1 delims=/" %%G IN ("%ipfull%") DO set ip=%%G

echo Connecting to device with IP %ip%...
adb connect %ip%
