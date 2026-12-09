---
title: "Apple container vs Docker: a command cheat sheet for migrating your muscle memory"
description: "Side-by-side command reference for Apple's container CLI and Docker: build, run, logs, exec, prune, registry and machine management, plus the structural differences that break your reflexes."
summary: "Apple's container is a Swift CLI that runs Linux containers as lightweight VMs on Apple silicon and consumes OCI images, while Docker is a daemon-based, cross-platform engine. The good news is that the command surface is deliberately Docker-like, so most muscle memory transfers. This is the translation table I keep next to the terminal: the mental model (system, machine, container versus dockerd and docker context), a task-by-task equivalence table, the gotchas that actually bite, and four migration snippets for build, debug, publish and host switching."
date: 2026-12-09
draft: false
tags: ["containers", "macos", "docker", "apple-silicon", "cli"]
categories: ["infrastructure"]
featureimage: "/img/blog/apple-container-vs-docker/cover.png"
featureimagecaption: "Same verbs, different machinery: Apple's container runs each Linux container as a lightweight VM, Docker runs them inside a shared daemon."
---

Apple's [`container`](https://github.com/apple/container) is a Swift CLI that runs Linux containers as lightweight virtual machines on Apple silicon, on macOS 26 and later, and pulls standard OCI images. Docker is a daemon-based engine with a head start of more than a decade, a huge ecosystem and cross-platform parity.

The interesting part for anyone who types `docker ps` a hundred times a day: the `container` command surface is deliberately Docker-like. Verbs, flags and argument order were clearly chosen so that your fingers keep working. Most of what you know transfers unchanged — and the handful of things that do not transfer are structural, not cosmetic.

This post is the cheat sheet I keep open while migrating. Command names and flags below were checked against the `container` CLI documentation; anything marked ⚠️ is an analogue I could not confirm flag-for-flag, so run `container <command> --help` before you put it in a script.

![Two terminal columns side by side: lightweight VM cubes over an Apple silicon chip on the left, a container-ship whale on the right](/img/blog/apple-container-vs-docker/cover.png)

## Mental model: three layers, two names

The mental model is three layers. In Docker you have `dockerd` running on a Linux host, and `docker` as the client. With `container` the same three jobs are split differently:

| Concept | apple/container | Docker |
|---|---|---|
| Runtime/daemon | `container system` (start/stop/status/logs/df) | `dockerd` / `docker system` |
| Host/VM | `container machine` (create/list/start/stop/delete) | `docker context` (points at already-running hosts — does NOT start them) |
| Container CLI | `container` | `docker` |

The important asymmetry: in Docker, the Linux host is someone else's problem — Docker Desktop, Colima, a remote box. A context is just a pointer to an endpoint that is already running. In `container`, the Linux host is a first-class object you own: `container machine` can create the VM, start it, stop it, delete it. There is no client/server split to configure, but there is a VM lifecycle to manage.

Practically, that means one habit change before anything else: bring the runtime up.

```bash
container system start      # start the background service
container system status     # is it running?
container system df         # disk usage of the image/container store
```

By default you get one Linux VM per user. Until `container system start` has done its job, every other subcommand has nothing to talk to.

## Command equivalence table

Same task, two CLIs. Left column is the intent, then `container`, then `docker`.

| Task | container | docker |
|---|---|---|
| Build | `container build -t app:latest .` | `docker build -t app:latest .` |
| Run interactive | `container run -it ubuntu:latest /bin/bash` | `docker run -it ubuntu:latest /bin/bash` |
| Run detached + port | `container run -d --name web -p 8080:80 nginx:latest` | `docker run -d --name web -p 8080:80 nginx:latest` |
| Env + limits | `container run -e NODE_ENV=production --cpus 2 --memory 1G node:18` | `docker run -e NODE_ENV=production --cpus 2 --memory 1g node:18` |
| List running | `container list` | `docker ps` |
| List all | `container list` (⚠️ verify all-vs-running flag equivalence) | `docker ps -a` |
| Start | `container start [--attach] [--interactive] <id>` | `docker start <name>` |
| Stop | `container stop <id>` | `docker stop <name>` |
| Kill | `container kill <id>` ⚠️ | `docker kill <name>` |
| Remove | `container delete <id>` (alias `rm`) | `docker rm <name>` |
| Logs | `container logs <id>` | `docker logs --tail 100 -f <name>` |
| Exec | `container exec -it <id> sh` ⚠️ | `docker exec -it <name> sh` |
| Copy | `container copy <id>:/path ./` (alias `cp`) ⚠️ | `docker cp <name>:/path ./` |
| Inspect | `container inspect <id>` ⚠️ | `docker inspect <name>` |
| Stats | `container stats` ⚠️ | `docker container stats` |
| Pull | `container image pull ubuntu:latest` | `docker image pull ubuntu:latest` |
| Push | `container image push registry/app:latest` | `docker image push registry/app:latest` |
| Tag | `container image tag web-test some-registry.example.com/fido/web-test:latest` | `docker image tag web-test some-registry.example.com/fido/web-test:latest` |
| Prune images | `container image prune [--all]` | `docker image prune -a` |
| Prune everything | `container prune && container image prune && container volume prune && container network prune` | `docker system prune` |
| Registry login | `container registry login <host>` ⚠️ | `docker login <host>` |
| Host/VM | `container machine create` / `container machine set-default <id>` | `docker context use my-context` |
| Builder | `container builder start` | `docker buildx create --use` |

Read the table vertically and the pattern is obvious: `run`, `build`, `start`, `stop`, `logs`, `delete` take arguments in the same order, and `-i`, `-t`, `-d`, `-e`, `-p`, `--name`, `--cpus` and `--memory` mean what you expect. Even the memory suffix is forgiving: `1G` and `1g` are both fine, so scripts copied from Docker docs keep working.

## Gotchas that actually bite

**There is no single `system prune`.** The `container` CLI prunes each resource class separately. Where Docker gives you one broom, `container` gives you four:

```bash
container prune          # stopped containers
container image prune --all
container volume prune
container network prune
```

Chain them with `&&` when you really want the Docker `system prune` behaviour, and skip the volume sweep when you have data you care about.

**Port publishing is identical.** `-p host:container` behaves the same way, including the `-p 8080:80` ordering that people get wrong once and never again. This is one of the few places where no translation is needed at all.

**One Linux VM per user by default.** Docker Desktop hides the VM; `container` does not. The VM is the isolation boundary, which is why startup is different and why `container system status` is the first thing to check when a command hangs. `container machine` exists precisely because the VM is yours to create and destroy.

**Dockerfiles port over; Compose workflows only partially.** A `Dockerfile` is consumed by `container build` the same way it is by `docker build`. Compose support in `apple/container` is not the same thing as Docker Compose — treat a large `compose.yaml` with depends_on graphs, profiles and overrides as a migration project, not a copy-paste.

**`docker context` points at a host; `container machine` is the host.** `docker context use my-context` never starts anything — if the remote engine is down, you get a connection error. `container machine start <id>` actually boots the VM. That difference in responsibility is the single biggest conceptual adjustment.

**Image names and tags are the same, images are not always.** Both pull OCI images by `registry/name:tag`, so your registry workflow is unchanged. The VM inside is Linux, so architecture still matters the same way it does with Docker on an M-series Mac.

## Migration snippets

Four everyday workflows, side by side. Keep the pairs in a scratch file during the transition.

### 1. Build and run a service

```bash
# Docker
docker build -t api:dev .
docker run -d --name api -p 3000:3000 -e NODE_ENV=production api:dev
docker logs --tail 50 -f api

# apple/container
container build -t api:dev .
container run -d --name api -p 3000:3000 -e NODE_ENV=production api:dev
container logs api
```

### 2. Debug a running container

```bash
# Docker
docker exec -it api sh
docker inspect api
docker cp api:/app/logs ./logs

# apple/container
container exec -it api sh
container inspect api
container copy api:/app/logs ./logs
```

`container inspect` and `container copy` are ⚠️ analogues: the verbs exist, but confirm output shape (JSON layout, `inspect` array versus object) before parsing them with `jq`.

### 3. Tag, push and clean up

```bash
# Docker
docker image tag api:dev registry.example.com/team/api:1.4.0
docker image push registry.example.com/team/api:1.4.0
docker system prune -a

# apple/container
container image tag api:dev registry.example.com/team/api:1.4.0
container image push registry.example.com/team/api:1.4.0
container prune
container image prune --all
container volume prune
container network prune
```

### 4. Switch host / machine

```bash
# Docker — point at an engine that is already running somewhere
docker context ls
docker context use remote-build
docker context use default

# apple/container — own the VM lifecycle
container machine list
container machine create
container machine set-default <machine-id>
container machine stop <machine-id>
```

The Docker sequence assumes somebody else keeps `remote-build` alive. The `container` sequence is the whole lifecycle, which is more work to write and less work to guess when something breaks.

## Verdict: which one to reach for

On Apple silicon, `container` is a credible daily driver. It is small, it starts fast, it does not ship a commercial desktop app, and the CLI you already know mostly works. For the inner loop — build an image, run it, read logs, exec in, throw the container away — the switch costs a handful of commands and one new habit (`container system start`).

Docker still wins where the problem is bigger than one machine: multi-platform builds, Compose-heavy local topologies, CI pipelines that must match production byte for byte, and any team whose tooling expects a Docker socket. None of that is a knock on `container`; it is a different scope.

The pragmatic setup is both installed, with `container` as the default for single-container work and Docker kept for Compose and buildx. Which is exactly what the cheat sheet is for: you should not have to remember which CLI you are in until the moment you type `prune`.

If you are running Kubernetes locally on top of this runtime, read the companion piece on [Apple container 1.7.1 and local Kubernetes clusters](/en/blog/apple-container-kubernetes-cluster/) — the cluster nodes are containers too, and the lifecycle isolation rules there are the same reason `container machine` exists.

At EF-TECH, we help engineering teams standardise local development environments and keep laptop-to-production parity predictable. [Contact us](/en/contato/) if you want to simplify the container workflow across your team, or browse more engineering notes on the [blog](/en/blog/).

## Links and References

- **Apple `container` repository** — [github.com/apple/container](https://github.com/apple/container)
- **Apple `container` command reference** — [github.com/apple/container/blob/main/docs/command-reference.md](https://github.com/apple/container/blob/main/docs/command-reference.md)
- **Docker CLI reference** — [docs.docker.com/reference/cli/docker/](https://docs.docker.com/reference/cli/docker/)
- **Docker contexts** — [docs.docker.com/engine/manage-resources/contexts/](https://docs.docker.com/engine/manage-resources/contexts/)
