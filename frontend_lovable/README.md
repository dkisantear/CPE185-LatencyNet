# Lovable Frontend

We will build a lightweight dashboard in Lovable to display the most recent latency reported by each node.

## Data Sources (TBD)
- Decide whether to pull directly from Azure IoT Hub, a Function API, or a storage-backed API.
- Plan for minimal caching to avoid rate limits while keeping data fresh.

## TODOs
- Decide data source for the frontend: direct API vs. storage vs. Function.
- Create a minimal page that lists devices with their latest `latency_ms` and timestamp.
- Document any export/build artifacts that should live in this folder once available.

