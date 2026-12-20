# DevOps and infrastructure automation lab

A learning portfolio for CI/CD, containerization and infrastructure operations.

## Pipeline concept

```mermaid
flowchart LR
  G[Git commit] --> C[CI build]
  C --> T[Tests]
  T --> I[Container image]
  I --> V[Validation environment]
```

## Technical areas

- Jenkins pipeline stages, build logs and repeatability.
- Docker images and deployment configuration.
- Ansible and Terraform concepts for consistent infrastructure.
- Monitoring, secret management and rollback planning.

## Existing public learning repositories

- [Jenkins](https://github.com/wmadridi/jenkins)
- [DockerJenkins](https://github.com/wmadridi/Dockerjenkins)
- [Nginx](https://github.com/wmadridi/nginx)

These links identify learning repositories on this account; check each repository's history and license before reusing its contents.
