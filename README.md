# Infra Mini Stack (FastAPI + Docker + Prometheus/Grafana)

## Quick Start
1) Install Docker Desktop (or Docker Engine).
2) Clone this repo and run:
```bash
docker compose up -d --build
```
3) Check services:
- App: http://localhost:8000/health
- Prometheus: http://localhost:9090/targets
- Grafana: http://localhost:3000  (user: admin, pass: admin)

## Basic Alert (CPU > 80% for 5m)
Alert rule is in `prometheus/alerts.yml`. To load rules, Prometheus is started with `--web.enable-lifecycle`.
You can POST to `/-/reload` to reload configs:
```bash
curl -X POST http://localhost:9090/-/reload
```

## Common Issues (FAQ)
- **Port already in use**: Change the host ports in `compose.yaml` or stop conflicting services.
- **App healthcheck failing**: `docker logs miniapp` and try `curl http://localhost:8000/health` inside the container.
- **Grafana no data**: Ensure Prometheus target is `UP` on the Targets page; datasource is auto-provisioned.

## Clean up
```bash
docker compose down -v
```

## Notes
- This is a local practice stack for interviews: containerized app, observability, and basic alert.
- For production: add persistence, auth, backups, dashboards, alertmanager, etc.
