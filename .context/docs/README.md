# Documentation Index

Welcome to the repository knowledge base. Start with the project overview, then dive into specific guides as needed.

**Blog Posts Reference**

The following blog posts have been added to the documentation index:
- [Add Trivy Security Scans to GitHub Actions](../../content/en/blog/trivy-github-action/index.md) (en) — official Trivy Action `v0.36.0`, image/filesystem/config scans, SARIF reporting, and the explicit nonzero `exit-code` needed to fail a workflow on findings
- [Adicione verificações de segurança com Trivy ao GitHub Actions](../../content/pt-br/blog/trivy-github-action/index.md) (pt-br) — Trivy Action oficial `v0.36.0`, verificações de imagem/sistema de arquivos/configuração, relatório SARIF e o `exit-code` não zero explícito necessário para reprovar o workflow por achados
- [AI Coding Agents Need Project Memory, Not Just a Bigger Context Window](../../content/en/blog/ai-memory-for-coding-agents.md) (en) — explains ai-memory's capture, consolidation, recall, and handoff workflow, with containerized GLPI deployment context and privacy caveats
- [Agentes de programação precisam de memória de projeto, não apenas de mais contexto](../../content/pt-br/blog/ai-memory-para-agentes-de-programacao.md) (pt-br) — explica o fluxo de captura, consolidação, recuperação e transferência do ai-memory, com contexto de implantação containerizada do GLPI e cuidados de privacidade
- [mcp-glpi v1.2.0: GLPI High-Level API v3.0 by Default, With v2.x Compatibility](../../content/en/blog/mcp-glpi-1-2-0.md) (en) — `eftechcombr/mcp-glpi` `v1.2.0` (npm `3.5.0`): GLPI High-Level API `v3.0` as default target for GLPI 12, configurable `GLPI_API_VERSION` and `api_version`, `normalizeApiVersion`, `apiVersion` status reporting, `ITEMTYPE_PATH_MAP` fixes (`Management/License`, `Project`), version-aware `scripts/smoke.ts` team checks, `/logout`-free `killSession()`, and multi-arch GHCR images (`1.2.0`, `1.2`, `3.5.0`, `latest`)
- [mcp-glpi v1.2.0: High-Level API v3.0 do GLPI como padrão, com compatibilidade v2.x](../../content/pt-br/blog/mcp-glpi-1-2-0.md) (pt-br) — `eftechcombr/mcp-glpi` `v1.2.0` (npm `3.5.0`): High-Level API `v3.0` como alvo padrão no GLPI 12, `GLPI_API_VERSION` e `api_version` configuráveis, `normalizeApiVersion`, relatório de `apiVersion`, correções do `ITEMTYPE_PATH_MAP` (`Management/License`, `Project`), smoke tests cientes do formato de equipe por versão, `killSession()` sem `/logout` e imagens multi-arch no GHCR (`1.2.0`, `1.2`, `3.5.0`, `latest`)
- [Apple container 1.7.1: Local Kubernetes Clusters in Lightweight macOS VMs](../../content/en/blog/apple-container-kubernetes-cluster.md) (en) — Apple `container` 1.7.1 `container cluster`: lightweight VM-backed local Kubernetes clusters on macOS, automatic kubeconfig wiring, heterogeneous worker pools, node lifecycle isolation, `--shared-image-store` security caveats, and custom Cilium CNI
- [Apple container 1.7.1: clusters Kubernetes locais em VMs leves no macOS](../../content/pt-br/blog/apple-container-kubernetes-cluster.md) (pt-br) — `container cluster` no Apple `container` 1.7.1: clusters Kubernetes locais em VMs leves no macOS, kubeconfig automático, pools heterogêneos de workers, isolamento de nós, ressalvas de segurança do `--shared-image-store` e CNI Cilium customizada
- [GLPI 12.0.1 and 12.0.2: 13 Upstream Security Fixes and Fixing the Docker Publish Race](../../content/en/blog/glpi-12-0-1-and-12-0-2.md) (en) — EF-TECH `eftechcombr/glpi` `v12.0.1` (`glpi-2.12.2`) and `v12.0.2` (`glpi-2.12.3`): 13 upstream security fixes, PHP 8.5.12 / MariaDB 12.3.2 / Valkey 9.1.0 validation, and consolidated Docker publish workflow ordering PHP-FPM before Nginx
- [GLPI 12.0.1 e 12.0.2: 13 Correções de Segurança e o Fim da Race Condition no Build Docker](../../content/pt-br/blog/glpi-12-0-1-and-12-0-2.md) (pt-br) — `eftechcombr/glpi` `v12.0.1` (`glpi-2.12.2`) e `v12.0.2` (`glpi-2.12.3`): 13 correções de segurança upstream, validação com PHP 8.5.12 / MariaDB 12.3.2 / Valkey 9.1.0 e workflow Docker consolidado publicando PHP-FPM antes do Nginx
- [GLPI 12.0.3: EF-TECH Container and Helm Chart Update](../../content/en/blog/glpi-12-0-3.md) (en) — GLPI 12.0.3 packaged with Helm chart 2.14.1; synchronized Docker and Helm image tags, with PHP 8.5.13 and Nginx 1.31.7 unchanged and no unsupported upstream release-note claims
- [GLPI 12.0.3: atualização dos contêineres e do Helm Chart da EF-TECH](../../content/pt-br/blog/glpi-12-0-3.md) (pt-br) — GLPI 12.0.3 empacotado com Helm chart 2.14.1; tags Docker e Helm sincronizadas, PHP 8.5.13 e Nginx 1.31.7 sem alteração e sem afirmações não confirmadas sobre notas upstream
- [WireGuard Container 1.0.20260223: Go Health Check, Alpine 3.24, OTLP Peer Logging, and Release-Driven Builds](../../content/en/blog/wireguard-container-1-0-20260223.md) (en) — `eftechcombr/wireguard` `1.0.20260223`: Go 1.27.4 health check replacing Python, Alpine 3.24, structured stdout and OTLP/HTTP peer logging, pinned `iptables`, hardened `entrypoint.sh`, and release-driven multi-arch CI/CD
- [WireGuard Container 1.0.20260223: Health Check em Go, Alpine 3.24, Logs OTLP de Peers e Builds por Release](../../content/pt-br/blog/wireguard-container-1-0-20260223.md) (pt-br) — `eftechcombr/wireguard` `1.0.20260223`: health check em Go 1.27.4 substituindo Python, Alpine 3.24, logs estruturados de peers em stdout e OTLP/HTTP, `iptables` fixado, `entrypoint.sh` endurecido e CI/CD multi-arch orientado a releases
- [AWS Emulator: Test Against AWS Without an Account or a Deployment](../../content/en/blog/aws-emulator-local-testing.md) (en) — Official AWS Emulator (Nov 11, 2026): single local HTTPS endpoint, fixed account `000000000000`, in-memory state, Docker Compose setup, generated credentials/CA files, per-SDK env vars, and the caveats — `127.0.0.1` vs `localhost`, host prefix injection, Java PKCS12 trust store, port coupling, S3 Control unreachable, 2 GiB cap and exit 137
- [AWS Emulator: teste contra a AWS sem conta e sem deploy](../../content/pt-br/blog/aws-emulator-local-testing.md) (pt-br) — AWS Emulator oficial (11/11/2026): endpoint HTTPS local único, conta fixa `000000000000`, estado em memória, setup com Docker Compose, arquivos de credencial/CA gerados, variáveis por SDK e as armadilhas — `127.0.0.1` vs `localhost`, injeção de host prefix, trust store PKCS12 no Java, acoplamento de porta, S3 Control inalcançável, limite de 2 GiB e exit 137
- [OctoDoctor: Your Argo CD Anti-Pattern Guide, Now Executable](../../content/en/blog/octodoctor-argocd-anti-patterns.md) (en) — OctoDoctor read-only Argo CD anti-pattern scanner: 26 rules, `--directory` and `--export` modes, HTML/JSON/YAML reports, exit-code CI gate, the `none → high → medium` adoption path and the `octodoctor-report` agent skill
- [OctoDoctor: o guia de antipadrões do Argo CD virou executável](../../content/pt-br/blog/octodoctor-argocd-anti-patterns.md) (pt-br) — Scanner read-only de antipadrões do Argo CD: 26 regras, modos `--directory` e `--export`, relatórios HTML/JSON/YAML, gate de CI pelo código de saída, progressão `none → high → medium` e a skill `octodoctor-report`
- [OpenShell: The Guardrail Lives Outside the Agent Sandbox](../../content/en/blog/openshell-cncf-agent-sandbox.md) (en) — OpenShell in the CNCF Sandbox: four YAML control dimensions, the NetworkPolicy-versus-L7 argument, the eight-step Kubernetes control path, runtime policy updates without restart, Kyverno admission, and the comparison with Agent Substrate
- [OpenShell: o guardrail mora fora do sandbox do agente](../../content/pt-br/blog/openshell-cncf-agent-sandbox.md) (pt-br) — OpenShell no CNCF Sandbox: quatro dimensões de controle em YAML, o argumento NetworkPolicy versus L7, o caminho de controle de oito etapas no Kubernetes, política em runtime sem restart, admissão com Kyverno e a comparação com o Agent Substrate
- [This Week in AI: Weight-Space Programming, Multi-Agent Orchestration, and Spec-Driven Development 2.0](../../content/en/blog/ai-weekly-2026-11-07.md) (en) — GPT-6 Astra editing Qwen weights without backpropagation, OpenBot free multi-agent orchestration, and Google's Elephant Goldfish Model for spec-driven development 2.0
- [Esta semana em IA: programação no espaço de pesos, orquestração multiagente e Spec-Driven Development 2.0](../../content/pt-br/blog/ai-weekly-2026-11-07.md) (pt-br) — GPT-6 Astra editando pesos do Qwen sem backpropagation, orquestração multiagente gratuita com OpenBot e o Elephant Goldfish Model para spec-driven development 2.0
- [mcp-glpi 3.4: conecte assistentes de IA ao GLPI com MCP](../../content/pt-br/blog/mcp-glpi.md) (pt-br) — Post sobre OAuth2, 88 ferramentas, busca multicritério, cobertura ITIL, estatísticas, segurança MCP e transporte stdio/Streamable HTTP multi-tenant
- [GLPI 12.0.0: Official Major Release and EF-TECH Cloud-Native Distribution](../../content/en/blog/glpi-12-0-0/index.md) (en) — Official release of GLPI 12.0.0, EF-TECH Helm chart 2.12.0 and unprivileged Docker images, rewritten Knowledge Base, Session Manager, and Sudo Mode
- [GLPI 12.0.0: Lançamento Oficial da Nova Versão Major e Distribuição Cloud-Native da EF-TECH](../../content/pt-br/blog/glpi-12-0-0/index.md) (pt-br) — Lançamento oficial do GLPI 12.0.0, Helm chart 2.12.0 e imagens Docker unprivileged da EF-TECH, nova Base de Conhecimento, Gerenciador de Sessões e Modo Sudo
- [GLPI 11.0.11: Security Release, Plugin Fixes, and New Features in eftechcombr/glpi](../../content/en/blog/glpi-11-0-11/index.md) (en) — EF-TECH release of GLPI 11.0.11 security release superseding 11.0.10, fixing 6 high vulnerabilities, custom Nginx config templates, and MySQL SSL support
- [GLPI 11.0.11: Release de Segurança, Correção de Plugins e Novos Recursos no eftechcombr/glpi](../../content/pt-br/blog/glpi-11-0-11/index.md) (pt-br) — Lançamento da EF-TECH do GLPI 11.0.11 corrigindo 6 vulnerabilidades de alta severidade, substituindo 11.0.10, templates customizados de Nginx e suporte a SSL no MySQL
- [GLPI 12.0.0-rc1 and Helm Chart 2.12.0: Subchart Modernization, Security Hardening, and High Availability](../../content/en/blog/glpi-12-0-0-rc1.md) (en) — EF-TECH release of GLPI 12.0.0-rc1 and Helm Chart 2.12.0 with Valkey subchart, PDB, HPA, S3 backup, and readOnlyRootFilesystem hardening
- [GLPI 12.0.0-rc1 e Helm Chart 2.12.0: modernização de subcharts, hardening e alta disponibilidade](../../content/pt-br/blog/glpi-12-0-0-rc1.md) (pt-br) — Lançamento da EF-TECH do GLPI 12.0.0-rc1 e Helm Chart 2.12.0 com subchart Valkey, PDB, HPA, backup S3 e hardening com readOnlyRootFilesystem
- [Understanding P99 and Tail Latency](../../content/en/blog/p99-tail-latency/index.md) (en) — Why the mean lies and how to eliminate tail latency bottlenecks in production
- [P99 e Latência de Cauda (Tail Latency)](../../content/pt-br/blog/p99-tail-latency/index.md) (pt-br) — Por que a média engana e como mitigar gargalos de latência de cauda em produção
- [Understanding RFC 10008: The HTTP QUERY Method](../../content/en/blog/rfc-10008-http-query.md) (en) — Standardizing HTTP QUERY as a safe and idempotent method with a body payload
- [Entendendo a RFC 10008: O Método HTTP QUERY](../../content/pt-br/blog/rfc-10008-http-query.md) (pt-br) — Padronizando o método HTTP QUERY como uma alternativa segura e idempotente com payload no corpo
- [Google SRE Principles: Evolution from Traditional Operations to Site Reliability Engineering](../../content/en/blog/google-sre-principles.md) (en) — Comprehensive overview of Google SRE principles from the SRE Book
- [Princípios SRE do Google: Evolução da Operações Tradicionais para a Engenharia de Confiabilidade de Sites](../../content/pt-br/blog/google-sre-principles.md) (pt-br) — Visão geral abrangente dos princípios SRE do Google, do Livro SRE

## Core Guides
- [Project Overview](./project-overview.md)
- [Architecture Notes](./architecture.md)
- [Development Workflow](./development-workflow.md)
- [Testing Strategy](./testing-strategy.md)
- [Glossary & Domain Concepts](./glossary.md)
- [Data Flow & Integrations](./data-flow.md)
- [Security & Compliance Notes](./security.md)
- [Tooling & Productivity Guide](./tooling.md)

## Repository Snapshot
- `archetypes/`
- `assets/`
- `config/`
- `content/`
- `data/`
- `i18n/`
- `layouts/`
- `public/`
- `README.md/`
- `resources/`
- `static/`
- `themes/`

## Document Map
| Guide | File | Primary Inputs |
| --- | --- | --- |
| Project Overview | `project-overview.md` | Roadmap, README, stakeholder notes |
| Architecture Notes | `architecture.md` | ADRs, service boundaries, dependency graphs |
| Development Workflow | `development-workflow.md` | Branching rules, CI config, contributing guide |
| Testing Strategy | `testing-strategy.md` | Test configs, CI gates, known flaky suites |
| Glossary & Domain Concepts | `glossary.md` | Business terminology, user personas, domain rules |
| Data Flow & Integrations | `data-flow.md` | System diagrams, integration specs, queue topics |
| Security & Compliance Notes | `security.md` | Auth model, secrets management, compliance requirements |
| Tooling & Productivity Guide | `tooling.md` | CLI scripts, IDE configs, automation workflows |

## Recent Blog Posts
- [Add Trivy Security Scans to GitHub Actions](../../content/en/blog/trivy-github-action/index.md) (en) — image/filesystem/configuration scans, SARIF reporting, and explicit CI gate behavior for the official Trivy Action
- [Adicione verificações de segurança com Trivy ao GitHub Actions](../../content/pt-br/blog/trivy-github-action/index.md) (pt-br) — verificações de imagem/sistema de arquivos/configuração, relatório SARIF e comportamento explícito do gate de CI com a Trivy Action oficial
- [AI Coding Agents Need Project Memory, Not Just a Bigger Context Window](../../content/en/blog/ai-memory-for-coding-agents.md) (en) — ai-memory's four-stage session continuity workflow, GLPI container deployment as a practical example, and privacy caveats
- [Agentes de programação precisam de memória de projeto, não apenas de mais contexto](../../content/pt-br/blog/ai-memory-para-agentes-de-programacao.md) (pt-br) — fluxo de continuidade em quatro etapas do ai-memory, implantação containerizada do GLPI como exemplo e cuidados de privacidade
- [Understanding P99 and Tail Latency](../../content/en/blog/p99-tail-latency/index.md) (en) — Why the mean lies and how to eliminate tail latency bottlenecks in production
- [P99 e Latência de Cauda (Tail Latency)](../../content/pt-br/blog/p99-tail-latency/index.md) (pt-br) — Por que a média engana e como mitigar gargalos de latência de cauda em produção
- [Understanding RFC 10008: The HTTP QUERY Method](../../content/en/blog/rfc-10008-http-query.md) (en) — Standardizing HTTP QUERY as a safe and idempotent method with a body payload
- [Entendendo a RFC 10008: O Método HTTP QUERY](../../content/pt-br/blog/rfc-10008-http-query.md) (pt-br) — Padronizando o método HTTP QUERY como uma alternativa segura e idempotente com payload no corpo
- [Understanding Site Reliability Engineering: Google's SRE Philosophy and Practices](../../content/en/blog/understanding-sre-google-sre-philosophy-practices.md) (en) — Deep dive into Google SRE principles: error budgets, progressive rollouts, and the engineering-first culture
- [Supabase agora é um app oficial do ChatGPT](../../content/pt-br/blog/supabase-chatgpt-app.md) (pt-br) — Supabase becomes official ChatGPT app with 29 integrated tools
- [Supabase Is Now an Official ChatGPT App](../../content/en/blog/supabase-chatgpt-app.md) (en) — English version of the same announcement
- [Google SRE Principles: Evolution from Traditional Operations to Site Reliability Engineering](./../../content/en/blog/google-sre-principles.md) (en) — Comprehensive overview of Google SRE principles from the SRE Book
- [Princípios SRE do Google: Evolução da Operações Tradicionais para a Engenharia de Confiabilidade de Sites](./../../content/pt-br/blog/google-sre-principles.md) (pt-br) — Visão geral abrangente dos princípios SRE do Google, do Livro SRE
