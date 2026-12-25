# Wisecow on Kubernetes

Wisecow (from https://github.com/nyrahul/wisecow) containerised, deployed on Kubernetes with TLS, and built through GitHub Actions.

## Files
- `Dockerfile` - image for the app
- `k8s/` - Deployment, Service and nginx config
- `.github/workflows/ci-cd.yml` - build, push and deploy
- `scripts/` - health checker (Bash) and log analyzer (Python)

## Run locally (Docker + kind)
```bash
docker build -t wisecow:latest .
kind create cluster
kind load docker-image wisecow:latest

openssl req -x509 -nodes -newkey rsa:2048 -days 30 -keyout tls.key -out tls.crt \
  -subj "/CN=wisecow.local" -addext "subjectAltName=DNS:wisecow.local"
kubectl create secret tls wisecow-tls --cert=tls.crt --key=tls.key

kubectl apply -f k8s/
kubectl rollout status deployment/wisecow
kubectl port-forward service/wisecow 8443:443
```
Open https://localhost:8443 (the browser will warn because the certificate is self-signed).

## CI/CD
On every push to `main`, the image is built and pushed to GitHub Container Registry. The deploy job then creates a temporary kind cluster on the runner, deploys that image and checks it over HTTPS. There is no permanent cluster; for one, the deploy job would use its kubeconfig stored as a secret.

## TLS
An nginx sidecar terminates TLS and forwards to Wisecow on port 4499. The certificate is self-signed and the key is not committed.

## Scripts
```bash
./scripts/health_check.sh https://example.com
python3 scripts/log_analyzer.py /var/log/nginx/access.log
```
