# Azure IoT Hub Notes

> NOTE: never commit connection strings or keys.

## Provisioned Resources
- Resource Group: `IoTGroup`
- IoT Hub: `LatencyHub` (Tier: Free F1 if available; fallback to S1)
- Region: `West US 2`

## Placeholders
- `devices.md` – track registered devices (`Rpi_Gateway`, `STM32_Master`, `STM32_Slave_1..3`).
- `routes.md` – capture how telemetry is routed toward the dashboard once defined.

## Next Actions
- Confirm IoT Hub tier availability before provisioning.
- Align shared access policies with the gateway and downstream services.
- Document any additional Azure resources (Functions, Storage, etc.) alongside routing decisions.

