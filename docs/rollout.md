# Lab rollout exercise
The deployment uses two replicas and a rolling update strategy with maxUnavailable=0 and maxSurge=1. A third slot must be schedulable during rollout. Readiness checks do not simulate dependencies in this tiny API.
Build the image with a new tag, make it available to your lab cluster, update the image reference, and apply the deployment. Use kubectl rollout status deployment/lab-health-api and inspect pod events if readiness fails. Test only on a cluster you control. This manifest has not been validated on a live cluster.
