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

### Individual AWS deployment

I repeated Tasks 6–10 in my own AWS Academy Learner Lab. Screenshots 05–09 show this three-pod deployment. The team exercise below used seven pods for the scaling and node drain tests.

#### Task 6 — EKS cluster

I created `tickets-eks` in `us-east-1`. The EKS console showed Kubernetes 1.37 and an active control plane.

![EKS console showing the active tickets-eks cluster](images/05-eks-cluster.png)

#### Task 7 — Container registry

I built the v2 image in CloudShell and pushed it to the private `tickets-web` repository in Amazon ECR. The registry listed the `v2` tag and an image size of 8.23 MB.

![The tickets-web repository in ECR with image tag v2](images/06-ecr-image.png)

#### Task 8 — Worker nodes

The managed node group `tickets-nodes` provided two `t3.medium` instances. Both workers reported `Ready` in the EKS console.

![The two Ready workers in tickets-nodes](images/07-eks-nodes.png)

#### Task 9 — Campus Tickets on AWS

In CloudShell I changed the image reference to the ECR address and applied the manifests. All three replicas became ready. The same Service that used `localhost` on Docker Desktop received a Classic Load Balancer DNS name on EKS. Both instances were in service.

The following address served Campus Tickets v2 on port 8080. The page showed student ID `e20221669` and pod `tickets-web-8cb98959d-7bf2s` on `ip-172-31-43-49.ec2.internal`.

```text
http://ab0d5688f850448a1880394a791a8aba-393140525.us-east-1.elb.amazonaws.com:8080
```

![EC2 load balancer details with two instances in service and the matching DNS name](images/08-load-balancer.png)

#### Task 10 — Node drain

I drained the worker that had served my browser request. Kubernetes evicted pod `7bf2s` and started its replacement, `b6dzj`, on the other worker. The other two pods kept their names. All three reported `1/1 Running` with zero restarts after the drain.

| Worker | Pod suffixes before drain | Pod suffixes after drain |
| --- | --- | --- |
| `ip-172-31-43-49.ec2.internal` | `7bf2s` | None |
| `ip-172-31-17-209.ec2.internal` | `fstfs`, `w4k6n` | `b6dzj`, `fstfs`, `w4k6n` |

CloudShell reported temporary delays while evicting CoreDNS and metrics-server pods. The retries succeeded, and the final message confirmed that the node was drained.

![CloudShell showing the pods before the drain, the drain command and the three running pods afterward](images/09-node-drain.png)

I refreshed Campus Tickets after the drain and confirmed that the page still loaded while all three pods were on one worker. I then ran `kubectl uncordon ip-172-31-43-49.ec2.internal`. The next `kubectl get nodes` showed both workers as `Ready`.

### Team exercise — Seven live tests

**Team 4 · Room 22** — TEK CHANSETHA, TAK TOEK and TANG NAKRY

Our team passed all seven live tests. The course dashboard also found all four AWS console pictures it checks (05–08). We used one AWS Academy Learner Lab for the team exercise.

#### From Docker Desktop to the team cluster

On Docker Desktop, the local node could use the image I built on my computer. On EKS, the two EC2 workers needed a registry they could reach. We used the `tickets-web:v2` image in Amazon ECR and set the image address and `TEAM_CODE` in the team's deployment. The manifests in this repository retain the local settings.

| Component | Local lab | Team deployment in AWS |
| --- | --- | --- |
| Cluster | Docker Desktop with one node | `tickets-eks` in `us-east-1` with two worker nodes |
| Image | Local `tickets-web:v2` | Amazon ECR repository `tickets-web`, tag `v2` |
| Service | `localhost:8080` | AWS load balancer on port `8080` |
| Traffic | Port `8080` to container port `80` | Same ports and pod selector |

The team used the following address during the test. The load balancer was removed during cleanup.

```text
http://a18c9aecf86a84f53a64189c2e176770-812162209.us-east-1.elb.amazonaws.com:8080
```

#### Team test results

| Test | Observed result |
| --- | --- |
| 1. Online | The page responded with our initial team code, `T4-8TUR`. |
| 2. Load spreading | Three different pods answered at the same address. |
| 3. Self-healing | A pod ending in `42pw2` replaced the one ending in `7rb89`. The address stayed the same. |
| 4. Scaling | All seven requested pods answered through the Service. |
| 5. Rolling update | The new code `T4-YM99` reached all seven pods. The monitor received all 160 responses during the update. |
| 6. Node drain | All seven pods ran on the remaining node, and the page kept answering. |
| 7. Clean-up | The monitor confirmed that the load balancer address no longer existed. |

The drain showed why the second worker mattered. Before the drain, three pods ran on one worker and four on the other. Kubernetes could schedule replacements on the remaining worker while the Service kept the same address. On my single-node cluster, there would have been nowhere else to schedule those replacements.

The live cleanup test checked the load balancer only. It could not verify deletion of the node group, the EKS cluster, the EC2 instances or the ECR repository.
