# CPE185 LatencyNet Architecture

## System Overview
- STM32 slave nodes capture sensor timings and forward latency events to an STM32 master for aggregation.
- The STM32 master pushes framed latency messages to the Raspberry Pi 5 gateway over UART.
- The Raspberry Pi publishes telemetry into Azure IoT Hub for downstream processing and visualization.

## Data Flow
```
STM32 Slave 1..N --> STM32 Master --> Raspberry Pi 5 Gateway --> Azure IoT Hub --> Azure processing --> Lovable Dashboard
```
TODO: replace ASCII diagram with a real PNG later.

## Latency Metric
- Formula: `latency_ms = (t_master_receive - t_slave_emit)`.
- `t_slave_emit` is timestamped by each STM32 slave when the event leaves its local queue.
- The STM32 master stamps `t_master_receive`, computes `latency_ms`, and embeds the value in the UART payload.

## Testing / Validation Plan
- Unit test embedded latency computation with simulated tick counters.
- Loopback-test UART framing between STM32 master and Raspberry Pi.
- Use Azure IoT Hub metrics to confirm message ingress volume and latency alerts.
- Build cloud integration tests that replay stored telemetry into the dashboard pipeline.

## Future Work
- Harden latency formula with synchronized clocks or offset calibration.
- Add storage/analytics path for historical latency trends.
- Introduce alerting rules for sustained latency breaches.
- Document production deployment topology and rollback steps.

