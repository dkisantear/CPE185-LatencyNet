"""Simple example that emits mock telemetry every 5 seconds."""

import json
import os
import sys
import time
from datetime import datetime, timezone

try:
    from azure.iot.device import IoTHubDeviceClient  # type: ignore
except ImportError:
    IoTHubDeviceClient = None  # type: ignore[assignment]


def create_client(connection_string: str):
    if IoTHubDeviceClient is None:
        raise RuntimeError(
            "azure-iot-device is not installed. Run 'pip install azure-iot-device'."
        )
    return IoTHubDeviceClient.create_from_connection_string(connection_string)


def main() -> None:
    connection_string = os.getenv("IOTHUB_DEVICE_CONNECTION_STRING")
    if not connection_string:
        print(
            "Set IOTHUB_DEVICE_CONNECTION_STRING in the environment before running this example.",
            file=sys.stderr,
        )
        sys.exit(1)

    client = create_client(connection_string)

    print("Sending fake telemetry every 5 seconds. Press Ctrl+C to stop.")
    try:
        while True:
            payload = {
                "src": "Rpi_Gateway",
                "latency_ms": 3.5,
                "seq": int(time.time()),
                "ts": datetime.now(timezone.utc).isoformat(),
            }
            message = json.dumps(payload)
            print(f"-> {message}")
            client.send_message(message)
            time.sleep(5)
    except KeyboardInterrupt:
        print("Stopping example sender.")
    finally:
        client.shutdown()


if __name__ == "__main__":
    main()

