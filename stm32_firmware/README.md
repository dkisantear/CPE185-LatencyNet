# STM32 Firmware

This directory holds STM32CubeIDE project(s) for the embedded portion of LatencyNet.

## Commit Guidelines
- Include the project `.ioc` configuration file for reproducible builds.
- Track `Core/`, `Drivers/`, and all source/header files that implement firmware logic.
- Exclude `Debug/`, `Release/`, and other generated build artifacts.
- Avoid committing CubeIDE workspace metadata that can be regenerated locally.

## File TODOs
- `latency_measurement.c` – implement timestamp capture, latency computation, and buffering before UART handoff.
- `uart_protocol.md` – define the message format sent to the Raspberry Pi gateway. Current JSON example:
  `{"src":"STM32_Slave_1","dst":"STM32_Master","latency_ms":3.7,"seq":42,"ts":"ISO8601"}`

