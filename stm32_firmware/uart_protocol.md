# UART Protocol Draft

## Payload Format
- Use newline-terminated JSON objects so the Raspberry Pi can read lines from the serial port.
- Required fields: `src`, `dst`, `latency_ms`, `seq`, `ts` (ISO 8601 in UTC).
- Optional: add `status` or `error` codes later if validation fails.

Each message example (no surrounding whitespace):
```
{"src":"STM32_Slave_1","dst":"STM32_Master","latency_ms":3.7,"seq":42,"ts":"2025-01-15T20:15:31.123Z"}
```

## Framing Strategy
- Configure UART at 115200 8N1.
- Terminate every JSON object with `\n` to allow simple line buffering on the Raspberry Pi (`readline()` semantics).
- Consider adding `\r\n` only if the gateway stack requires it.

## Example Payloads
```
{"src":"STM32_Slave_1","dst":"STM32_Master","latency_ms":3.7,"seq":42,"ts":"2025-01-15T20:15:31.123Z"}
{"src":"STM32_Slave_2","dst":"STM32_Master","latency_ms":4.2,"seq":43,"ts":"2025-01-15T20:15:31.208Z"}
{"src":"STM32_Slave_3","dst":"STM32_Master","latency_ms":3.9,"seq":44,"ts":"2025-01-15T20:15:31.292Z"}
```

Add a CSV variant later if needed for constrained parsing environments.

