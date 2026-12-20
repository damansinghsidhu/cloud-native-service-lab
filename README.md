# Cloud-native service lab
A small Python HTTP service used to demonstrate local health endpoints, non-root containers, Kubernetes resources, readiness/liveness probes and deployment validation. Independent lab only, not a production service.
## Local
```bash
python app.py
# In a second terminal:
curl http://127.0.0.1:8080/healthz
python -m unittest discover -s tests -v
```
## Docker
```bash
docker build -t lab-health-api:1.0 .
docker run --rm -p 127.0.0.1:8080:8080 lab-health-api:1.0
```
## Kubernetes lab
Make the image available to your cluster first (for example, load it into a local kind cluster, or push to your registry and update the deployment image reference). Use your own isolated test namespace.
```bash
kubectl create namespace portfolio-lab
kubectl -n portfolio-lab apply -f k8s/
kubectl -n portfolio-lab rollout status deployment/lab-health-api
kubectl -n portfolio-lab port-forward service/lab-health-api 8080:8080
# In another terminal:
curl http://127.0.0.1:8080/readyz
# Cleanup:
kubectl delete namespace portfolio-lab
```
On OpenShift, use an approved registry/image reference and namespace; the manifest avoids privileged mode and fixed Kubernetes UID. Validate the deployment against your cluster's security constraints.
## Security notes
ClusterIP only; no public ingress or credentials. Health probes are intentionally minimal and do not validate downstream dependencies. Python's built-in HTTP server is for this lab only. Container and cluster runtime checks require Docker/Kubernetes and are not claimed by unit tests.

See [rollout exercise](docs/rollout.md) for image updates and readiness checks.
