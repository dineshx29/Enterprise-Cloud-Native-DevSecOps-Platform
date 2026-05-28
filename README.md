# Enterprise Cloud Native DevSecOps Platform

A monorepo scaffold for an enterprise platform engineering system with a React dashboard, FastAPI microservices, NGINX gateway, PostgreSQL, Redis, RabbitMQ, Docker, Kubernetes, Terraform, Jenkins, GitHub Actions, ArgoCD, Prometheus, Grafana, Loki, Trivy, Bandit, and SonarQube.

## Layout

- `frontend/` - React dashboard
- `services/auth_service/` - auth and RBAC service
- `services/order_service/` - order workflow service
- `services/notification_service/` - async notification worker/API
- `services/analytics_service/` - metrics and reports service
- `gateway/` - NGINX reverse proxy config
- `infra/` - Docker, Kubernetes, monitoring, security, and Terraform assets
- `.github/workflows/` - CI pipeline

## Local run

1. Start the stack with Docker Compose.
2. Open the React dashboard.
3. Use the gateway to reach the APIs.

The repo currently contains a production-style scaffold rather than a full business implementation, so each service is intentionally thin and ready for domain expansion.
