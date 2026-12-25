# Kubernetes: from Your Computer to Amazon EKS

**TAK TOEK** · Student ID `e20221669` · GitHub [Toek77](https://github.com/Toek77)

## Part 1 — Campus Tickets on Docker Desktop

I deployed Campus Tickets on one local node. When I deleted a pod, Kubernetes replaced it. I then scaled the Deployment to five pods, released v2, rolled back to v1 and restored v2. The final Deployment has three ready replicas.

### Task 1 — Start the local cluster

I created a single-node cluster in Docker Desktop using kubeadm. After selecting the `docker-desktop` context, I ran `kubectl get nodes`. The node reported `Ready` with Kubernetes `v1.36.1`.

### Task 2 — Build the application image

I built `tickets-web:v1` from the [Dockerfile](app/Dockerfile) using `nginx:1.30-alpine-slim`. At startup, NGINX fills the [configuration template](app/default.conf.template) with the student ID, pod name, node name and team code. The page shows which pod answered, and `/whoami` returns those values on one line.

The source files in this directory contain the final v2 release.

### Task 3 — Deploy three replicas and test the Service

The [Deployment](k8s/deployment.yaml) requests three replicas. The [Service](k8s/service.yaml) selects pods with the label `app: tickets-web` and forwards requests from `localhost:8080` to port `80` on a ready pod.

![Docker Desktop shows the tickets-web Deployment available with 3 of 3 pods running](images/01-local-cluster.png)

The first browser test showed the blue v1 page. Pod `tickets-web-55df655fdc-k7cmv` served the request on `docker-desktop`.

![Campus Tickets v1 at localhost:8080 shows student ID e20221669 and the responding pod](images/02-local-v1.png)

### Task 4 — Test self-healing and scaling

I deleted `tickets-web-55df655fdc-k7cmv`. Its replacement, `tickets-web-55df655fdc-gqghg`, was six seconds old when I checked the list. The other two pods kept their names. All three showed `1/1 Running`.

![Git Bash shows the original pods, the deletion and the replacement pod](images/03-self-healing.png)

I ran `kubectl scale deployment tickets-web --replicas=5` and checked `kubectl get pods`. All five pods were running with zero restarts. This added capacity, but all five still depended on the same node.

### Task 5 — Update, roll back and restore

I changed the heading from blue to green and updated both the page and `/whoami` to v2. I built `tickets-web:v2`, changed the image in the Deployment and applied the manifests. The replica count returned to three because the file still specified `replicas: 3`. The readiness probe checks `/whoami` before a new pod receives traffic.

![Campus Tickets v2 at localhost:8080 shows the green heading and student ID e20221669](images/04-local-v2.png)

| Deployment revision | Image | Action |
| --- | --- | --- |
| 1 | `tickets-web:v1` | Initial deployment |
| 2 | `tickets-web:v2` | Rolling update |
| 3 | `tickets-web:v1` | Rollback with `kubectl rollout undo deployment/tickets-web` |
| 4 | `tickets-web:v2` | Restore with `kubectl apply -f k8s/` |

#### Final Service check

After restoring v2, I checked the same address ten times.

```bash
for i in $(seq 1 10); do curl -fsS http://localhost:8080/whoami; done
```

All ten responses returned `v2`, student ID `e20221669` and node `docker-desktop`. Three different pods answered through the same Service.

| Responding pod | Requests |
| --- | ---: |
| `tickets-web-84d897bc76-pfdn5` | 6 |
| `tickets-web-84d897bc76-fkpm5` | 2 |
| `tickets-web-84d897bc76-fgcv5` | 2 |

## Part 2 — Amazon EKS

The team lab is pending. The next test is to run Campus Tickets on two EKS worker nodes and check whether the site stays available when one node is drained.
