---
title: "Apple container vs Docker: um guia de comandos para migrar sem perder o reflexo"
description: "Referência lado a lado dos comandos da CLI container da Apple e do Docker: build, run, logs, exec, prune, registry e gerenciamento de máquinas, além das diferenças estruturais que quebram o reflexo."
summary: "A container da Apple é uma CLI em Swift que roda containers Linux como VMs leves em Apple silicon e consome imagens OCI, enquanto o Docker é um engine com daemon e paridade multiplataforma. A boa notícia é que a superfície de comandos foi feita de propósito para parecer Docker, então quase toda a memória muscular migra. Esta é a tabela de tradução que deixo aberta ao lado do terminal: o modelo mental (system, machine e container contra dockerd e docker context), a equivalência tarefa por tarefa, os tropeços que realmente machucam e quatro receitas de migração para build, debug, publicação e troca de host."
date: 2026-12-09
draft: false
tags: ["containers", "macos", "docker", "apple-silicon", "terminal"]
categories: ["infraestrutura"]
featureimage: "/img/blog/apple-container-vs-docker/cover.png"
featureimagecaption: "Mesmos verbos, máquina diferente: a container da Apple roda cada container Linux como uma VM leve, o Docker roda tudo dentro de um daemon compartilhado."
---

A [`container`](https://github.com/apple/container) da Apple é uma CLI escrita em Swift que roda containers Linux como máquinas virtuais leves em Apple silicon, no macOS 26 ou superior, e puxa imagens OCI padrão. O Docker é um engine baseado em daemon, com mais de uma década de estrada, um ecossistema enorme e paridade entre plataformas.

O ponto interessante para quem digita `docker ps` cem vezes por dia: a superfície de comandos da `container` foi feita deliberadamente parecida com a do Docker. Os verbos, as flags e a ordem dos argumentos foram escolhidos para os seus dedos continuarem funcionando. Quase tudo o que você sabe migra sem alteração — e o pouco que não migra é estrutural, não cosmético.

Este post é a cola que eu deixo aberta durante a migração. Os comandos e flags abaixo foram conferidos na documentação da CLI `container`; o que estiver marcado com ⚠️ é um análogo que eu não consegui confirmar flag por flag, então rode `container <comando> --help` antes de colocar em script.

![Duas colunas de terminal lado a lado: cubos de VM leve sobre um chip Apple silicon à esquerda, um navio-cargueiro em forma de baleia à direita](/img/blog/apple-container-vs-docker/cover.png)

## Modelo mental: três camadas, dois nomes

O modelo é o mesmo de sempre: runtime, host e cliente. No Docker você tem o `dockerd` rodando num host Linux e o `docker` como cliente. Na `container`, os mesmos três papéis aparecem divididos de outro jeito:

| Conceito | apple/container | Docker |
|---|---|---|
| Runtime/daemon | `container system` (start/stop/status/logs/df) | `dockerd` / `docker system` |
| Host/VM | `container machine` (create/list/start/stop/delete) | `docker context` (aponta para hosts já em execução — NÃO os inicia) |
| CLI de containers | `container` | `docker` |

A assimetria importante: no Docker, o host Linux é problema de outra pessoa — Docker Desktop, Colima, uma máquina remota. Um contexto é só um ponteiro para um endpoint que já está no ar. Na `container`, o host Linux é um objeto de primeira classe que pertence a você: o `container machine` cria a VM, inicia, para e apaga. Não existe separação cliente/servidor para configurar, mas existe um ciclo de vida de VM para gerenciar.

Na prática, isso significa uma mudança de hábito antes de qualquer coisa: subir o runtime.

```bash
container system start      # sobe o serviço de background
container system status     # está rodando?
container system df         # uso de disco do store de imagens/containers
```

Por padrão você tem uma VM Linux por usuário. Enquanto o `container system start` não rodou, todo o resto não tem com quem conversar.

## Tabela de equivalência de comandos

Mesma tarefa, duas CLIs. A primeira coluna é a intenção, depois `container` e `docker`.

| Tarefa | container | docker |
|---|---|---|
| Build | `container build -t app:latest .` | `docker build -t app:latest .` |
| Rodar interativo | `container run -it ubuntu:latest /bin/bash` | `docker run -it ubuntu:latest /bin/bash` |
| Rodar em background + porta | `container run -d --name web -p 8080:80 nginx:latest` | `docker run -d --name web -p 8080:80 nginx:latest` |
| Env + limites | `container run -e NODE_ENV=production --cpus 2 --memory 1G node:18` | `docker run -e NODE_ENV=production --cpus 2 --memory 1g node:18` |
| Listar em execução | `container list` | `docker ps` |
| Listar todos | `container list` (⚠️ confirme a equivalência da flag de todos vs. em execução) | `docker ps -a` |
| Iniciar | `container start [--attach] [--interactive] <id>` | `docker start <name>` |
| Parar | `container stop <id>` | `docker stop <name>` |
| Matar | `container kill <id>` ⚠️ | `docker kill <name>` |
| Remover | `container delete <id>` (alias `rm`) | `docker rm <name>` |
| Logs | `container logs <id>` | `docker logs --tail 100 -f <name>` |
| Exec | `container exec -it <id> sh` ⚠️ | `docker exec -it <name> sh` |
| Copiar | `container copy <id>:/path ./` (alias `cp`) ⚠️ | `docker cp <name>:/path ./` |
| Inspecionar | `container inspect <id>` ⚠️ | `docker inspect <name>` |
| Estatísticas | `container stats` ⚠️ | `docker container stats` |
| Pull | `container image pull ubuntu:latest` | `docker image pull ubuntu:latest` |
| Push | `container image push registry/app:latest` | `docker image push registry/app:latest` |
| Tag | `container image tag web-test some-registry.example.com/fido/web-test:latest` | `docker image tag web-test some-registry.example.com/fido/web-test:latest` |
| Limpar imagens | `container image prune [--all]` | `docker image prune -a` |
| Limpar tudo | `container prune && container image prune && container volume prune && container network prune` | `docker system prune` |
| Login no registry | `container registry login <host>` ⚠️ | `docker login <host>` |
| Host/VM | `container machine create` / `container machine set-default <id>` | `docker context use my-context` |
| Builder | `container builder start` | `docker buildx create --use` |

Lendo a tabela na vertical, o padrão salta: `run`, `build`, `start`, `stop`, `logs` e `delete` recebem argumentos na mesma ordem, e `-i`, `-t`, `-d`, `-e`, `-p`, `--name`, `--cpus` e `--memory` significam o que você já espera. Até o sufixo de memória é tolerante: `1G` e `1g` funcionam, então scripts copiados da documentação do Docker continuam rodando.

## Os tropeços que realmente machucam

**Não existe um `system prune` único.** A CLI `container` limpa cada classe de recurso separadamente. Onde o Docker te dá uma vassoura, a `container` te dá quatro:

```bash
container prune          # containers parados
container image prune --all
container volume prune
container network prune
```

Encadeie com `&&` quando você realmente quiser o comportamento do `system prune`, e pule a limpeza de volumes quando houver dado que importa.

**Publicação de porta é idêntica.** `-p host:container` funciona do mesmo jeito, inclusive a ordem `-p 8080:80` que todo mundo erra uma vez na vida e nunca mais. É um dos raros pontos em que tradução nenhuma é necessária.

**Uma VM Linux por usuário, por padrão.** O Docker Desktop esconde a VM; a `container` não esconde nada. A VM é a fronteira de isolamento — por isso o startup é diferente e por isso `container system status` é a primeira coisa a rodar quando um comando trava. O `container machine` existe justamente porque a VM é sua para criar e destruir.

**Dockerfile migra; fluxo com Compose, só em parte.** Um `Dockerfile` é consumido pelo `container build` do mesmo jeito que pelo `docker build`. O suporte a Compose na `apple/container` não é a mesma coisa que o Docker Compose — trate um `compose.yaml` grande, com grafo de `depends_on`, profiles e overrides, como projeto de migração, não como copiar e colar.

**`docker context` aponta para um host; `container machine` é o host.** `docker context use my-context` nunca inicia nada — se o engine remoto estiver fora do ar, você recebe erro de conexão. `container machine start <id>` de fato liga a VM. Essa diferença de responsabilidade é o maior ajuste conceitual da lista.

**Nomes e tags de imagem são iguais; as imagens nem sempre.** As duas puxam imagens OCI no formato `registry/name:tag`, então seu fluxo de registry não muda. A VM por dentro é Linux, então arquitetura continua importando tanto quanto importa com Docker num Mac da série M.

## Receitas de migração

Quatro fluxos do dia a dia, lado a lado. Vale manter os pares num arquivo de rascunho durante a transição.

### 1. Build e execução de um serviço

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

### 2. Debug de um container em execução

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

`container inspect` e `container copy` são análogos ⚠️: os verbos existem, mas confirme o formato da saída (layout do JSON, `inspect` como array ou objeto) antes de parsear com `jq`.

### 3. Tag, push e limpeza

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

### 4. Troca de host / máquina

```bash
# Docker — aponta para um engine que já está rodando em outro lugar
docker context ls
docker context use remote-build
docker context use default

# apple/container — o ciclo de vida da VM é seu
container machine list
container machine create
container machine set-default <machine-id>
container machine stop <machine-id>
```

A sequência do Docker parte do princípio de que alguém mantém o `remote-build` vivo. A da `container` é o ciclo de vida inteiro: mais trabalho para escrever e menos trabalho para adivinhar quando algo quebra.

## Veredito: qual usar em cada situação

Em Apple silicon, a `container` é um daily driver crível. É pequena, sobe rápido, não exige um app de desktop comercial e a CLI que você já conhece funciona quase toda. Para o loop interno — construir imagem, rodar, ler log, entrar com exec, jogar o container fora — a troca custa um punhado de comandos e um hábito novo (`container system start`).

O Docker continua ganhando quando o problema é maior que uma máquina: builds multiplataforma, topologias locais pesadas em Compose, pipelines de CI que precisam bater byte a byte com produção e qualquer time cujo ferramental espera um socket Docker. Nada disso é demérito da `container`; é outro escopo.

O arranjo pragmático é ter as duas instaladas, com a `container` como padrão para trabalho de um container só e o Docker mantido para Compose e buildx. Que é exatamente para isso que serve a cola: você não deveria precisar lembrar em qual CLI está até o momento em que digita `prune`.

Se você roda Kubernetes local em cima desse runtime, leia o texto companheiro sobre [Apple container 1.7.1 e clusters Kubernetes locais](/pt-br/blog/apple-container-kubernetes-cluster/) — os nós do cluster também são containers, e as regras de isolamento de ciclo de vida lá têm a mesma origem do `container machine`.

Na EF-TECH, ajudamos times de engenharia a padronizar ambientes de desenvolvimento local e a manter a paridade entre laptop e produção previsível. [Fale conosco](/pt-br/contato/) se quiser simplificar o fluxo de containers no seu time, ou explore outros artigos técnicos no nosso [blog](/pt-br/blog/).

## Links e Referências

- **Repositório da `container` da Apple** — [github.com/apple/container](https://github.com/apple/container)
- **Referência de comandos da `container`** — [github.com/apple/container/blob/main/docs/command-reference.md](https://github.com/apple/container/blob/main/docs/command-reference.md)
- **Referência da CLI do Docker** — [docs.docker.com/reference/cli/docker/](https://docs.docker.com/reference/cli/docker/)
- **Contextos do Docker** — [docs.docker.com/engine/manage-resources/contexts/](https://docs.docker.com/engine/manage-resources/contexts/)
