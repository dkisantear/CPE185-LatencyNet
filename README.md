## NEXT STEPS
1. Initialize git and push: `git init`, `git add .`, `git commit -m "chore: bootstrap latency net"`, then `git branch -M main`, `git remote add origin <your-repo-url>`, and `git push -u origin main`.
2. On the Raspberry Pi, export the connection string with `export IOTHUB_DEVICE_CONNECTION_STRING="<device-connection-string>"` (consider adding it to `~/.bashrc` for persistence).
3. Import or paste STM32 CubeIDE projects into `stm32_firmware/`.
4. Drop Lovable dashboard exports/build artifacts into `frontend_lovable/`.
5. Log newly provisioned Azure devices inside `azure/devices.md`.

