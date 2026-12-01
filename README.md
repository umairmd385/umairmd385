<p align="center">
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,100:087e8b&height=210&section=header&text=Md%20Umair&fontSize=64&fontColor=ffffff&animation=fadeIn&desc=DevOps%20%7C%20Cloud%20%7C%20Open%20Source&descAlignY=72" alt="Md Umair — DevOps, Cloud and Open Source" />
</p>
<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=22&pause=1500&color=38BDF8&center=true&vCenter=true&width=760&lines=Engineering+reliable+infrastructure;Automating+complexity;Building+secure+cloud-native+tools;Creator+of+Docker+Secret+Operator" alt="Engineering reliable infrastructure" />
</p>
<p align="center">
  <a href="https://www.linkedin.com/in/mdumair-devops/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:md.umair7335@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-334155?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://github.com/umairmd385?tab=repositories"><img src="https://img.shields.io/badge/GitHub-Explore_projects-181717?style=for-the-badge&logo=github" alt="Repositories" /></a>
</p>

## Engineering beyond deployments

I'm a DevOps & Cloud Engineer with 4+ years of experience operating production infrastructure across AWS, Azure and hybrid Kubernetes environments. I enjoy turning operational problems into reusable automation and building tools that make infrastructure safer and easier to operate.

| Production engineering | Platform automation | Open-source development |
| :--- | :--- | :--- |
| Kubernetes platforms supporting 19 microservices | SaaS provisioning reduced from 2 days to 30 minutes | Docker Secret Operator and node-watchdog |

## Featured open-source projects

### [Docker Secret Operator (DSO)](https://github.com/docker-secret-operator/dso)

**Docker-native secret lifecycle management, without requiring Kubernetes.**

DSO addresses the challenge of delivering and rotating application secrets in Docker Compose environments. Built in Go, it supports runtime injection, multiple secret providers, blue-green replacement strategies, access controls, log redaction and recovery mechanisms.

```mermaid
flowchart LR
    A[Secret providers] --> B[DSO agent]
    B --> C[Runtime injection]
    C --> D[Docker workload]
    B --> E[Rotation and recovery]
```

[![Repository](https://img.shields.io/badge/Source-GitHub-181717?logo=github)](https://github.com/docker-secret-operator/dso) [![Website](https://img.shields.io/badge/Website-DSO-087e8b)](https://dso.corecloudops.com) [![Documentation](https://img.shields.io/badge/Read-Documentation-2563eb)](https://dso.corecloudops.com/docs) [![Stars](https://img.shields.io/github/stars/docker-secret-operator/dso?style=flat)](https://github.com/docker-secret-operator/dso/stargazers)

### [node-watchdog](https://github.com/umairmd385/nodewatchdog)

**Automated node recovery for Amazon EKS.**

A Kubernetes CronJob developed to automate replacement of unhealthy EKS nodes and cleanup of orphaned VolumeAttachments, reducing manual recovery work.

```mermaid
flowchart LR
    A[Node health check] --> B{NotReady?}
    B -->|Yes| C[Recovery workflow]
    C --> D[Node replacement]
    C --> E[Orphaned attachment cleanup]
    B -->|No| F[Continue monitoring]
```

[![Repository](https://img.shields.io/badge/Source-GitHub-181717?logo=github)](https://github.com/umairmd385/nodewatchdog) [![Stars](https://img.shields.io/github/stars/umairmd385/nodewatchdog)](https://github.com/umairmd385/nodewatchdog/stargazers)

## How I build infrastructure

```mermaid
flowchart LR
    A[Source control] --> B[CI and security checks]
    B --> C[Container registry]
    B --> D[GitOps configuration]
    D --> E[Argo CD]
    E --> F[Kubernetes]
    C --> F
    F --> G[Metrics logs traces]
```

*Illustrative engineering workflows, not live production topology.*

## Engineering toolkit

<p align="center">
  <img src="https://skillicons.dev/icons?i=aws,azure,kubernetes,docker,terraform,go,python,bash,linux,jenkins,githubactions,gitlab,prometheus,grafana,git,nginx&perline=8" alt="Cloud and infrastructure engineering tools" />
</p>

| Domain | Technologies |
| :--- | :--- |
| Cloud & infrastructure | AWS, Azure, Huawei Cloud, Terraform, Linux |
| Kubernetes & GitOps | EKS, AKS, Helm, Argo CD, Karpenter, KEDA |
| Networking | Istio, Linkerd, Envoy Gateway, Gateway API, NGINX, Kong, APISIX |
| CI/CD & security | Jenkins, GitHub Actions, GitLab CI, IAM, RBAC, mTLS, secrets management |
| Observability | Prometheus, Grafana, VictoriaMetrics, VictoriaLogs, Loki, Vector, Jaeger |
| Development | Go, Python, Bash |

## What I'm exploring

- Secure secret lifecycle automation and recovery for Docker workloads.
- Kubernetes reliability, node lifecycle management and cloud-native networking.
- Observability-driven troubleshooting and platform engineering.
- Go-based infrastructure tooling and developer self-service.

## GitHub activity

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=umairmd385&show_icons=true&theme=tokyonight&hide_border=true" alt="GitHub statistics" />
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=umairmd385&layout=compact&theme=tokyonight&hide_border=true" alt="Public repository language statistics" />
</p>
<p align="center">
  <img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=umairmd385&theme=tokyo-night&hide_border=true" alt="GitHub contribution activity" />
</p>

<!-- After the snake workflow succeeds, uncomment this block:
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/umairmd385/umairmd385/output/github-contribution-grid-snake-dark.svg" />
  <img alt="Animated contribution snake" src="https://raw.githubusercontent.com/umairmd385/umairmd385/output/github-contribution-grid-snake.svg" />
</picture>
-->

## Let's build something reliable

Open to **DevOps, Cloud Engineering, SRE and Platform Engineering** opportunities worldwide, including Saudi Arabia, UAE and Qatar. Based in India; open to international relocation and remote opportunities.

Interested in collaborating on infrastructure automation, cloud-native security or open-source tooling? Connect with me on [LinkedIn](https://www.linkedin.com/in/mdumair-devops/) or [email me](mailto:md.umair7335@gmail.com).

<p align="center"><i>Automate the repetitive. Secure the critical. Engineer for failure.</i></p>
<p align="center"><img src="https://komarev.com/ghpvc/?username=umairmd385&label=Profile%20views&color=087e8b&style=flat" alt="Profile views" /></p>
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,100:087e8b&height=100&section=footer" alt="" />
