"""Placeholder script to bridge UART data to Azure IoT Hub."""

import os
import sys


def main() -> None:
    connection_string = os.getenv("IOTHUB_DEVICE_CONNECTION_STRING")
    if not connection_string:
        print(
            "Missing IOTHUB_DEVICE_CONNECTION_STRING in environment; cannot connect to Azure.",
            file=sys.stderr,
        )
        sys.exit(1)

    # TODO: open /dev/ttyAMA0 or /dev/ttyUSB0 at 115200 8N1 using pyserial.
    # TODO: read newline-delimited JSON frames from STM32 master.
    # TODO: instantiate IoTHubDeviceClient and send telemetry messages.

    print("TODO: read UART and send to Azure")


if __name__ == "__main__":
    main()

