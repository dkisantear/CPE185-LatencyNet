# Raspberry Pi Gateway

Purpose: bridge UART data from the STM32 master into Azure IoT Hub.

## Quick Start (placeholder)
1. Install dependencies: ensure Python 3 is available, then run `pip install -r requirements.txt`.
2. Set `IOTHUB_DEVICE_CONNECTION_STRING` as an environment variable (do not store it in code).
3. Execute `python3 serial_to_azure.py` to stream telemetry.

## Notes
- UART target: `/dev/ttyAMA0` or `/dev/ttyUSB0` at 115200 8N1 (see script TODOs).
- We will add a systemd service definition to auto-start on boot in a future iteration.

