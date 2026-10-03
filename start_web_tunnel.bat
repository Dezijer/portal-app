@echo off
title ODOCUST Public Web Tunnel
echo ===================================================
echo     ODOCUST Public Cloudflare Web Tunnel
echo ===================================================
echo.
if not exist cloudflared.exe (
    echo [INFO] Downloading cloudflared.exe binary...
    curl.exe -L -o cloudflared.exe https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe
)

echo Creating secure public HTTPS link for your dashboard...
cloudflared.exe tunnel --url http://127.0.0.1:8000 --no-autoupdate
pause
