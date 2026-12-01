---
title: "kagent: Implantação, Sandboxing e Governança de Agentes de IA no Kubernetes"
description: "Como o kagent une engenharia de plataforma e agentes de IA usando CRDs do Kubernetes, sandboxes do Agent Substrate com wake de 150ms e governança MCP nativa."
summary: "A maioria dos frameworks de agentes de IA atua na camada de aplicação. O kagent transforma a orquestração de agentes em infraestrutura cloud-native, implantando agentes conversacionais via CRDs do Kubernetes, isolando a execução em sandboxes com acordar em menos de 150ms e fornecendo governança e ferramentas nativas no protocolo MCP. Veja uma análise aprofundada da arquitetura do kagent e sua comparação com Asya, Google ADK, LangGraph, CrewAI e plataformas low-code."
date: 2026-11-30
draft: false
tags: ["kagent", "kubernetes", "ai-agents", "mcp", "cloud-native", "devops"]
categories: ["infraestrutura"]
featureimage: "/img/blog/kagent-kubernetes-ai-agents/cover.png"
featureimagecaption: "O kagent gerencia agentes de IA nativamente no Kubernetes via Custom Resource Definitions, executando-os em sandboxes isolados com tempo de wake abaixo de 150ms."
---

Times de engenharia de plataforma estão enfrentando um ponto de inflexão arquitetural: como hospedar, isolar, escalar e governar agentes autônomos de IA em ambientes de produção. Enquanto desenvolvedores conseguem prototipar agentes em dezenas de linhas de Python, os times de plataforma se deparam imediatamente com perguntas complexas: **Onde os agentes rodam com segurança? Como credenciais e ferramentas MCP são delimitadas? O que impede um agente de consumir recursos do cluster indefinidamente ou escapar do container?**

O [kagent](https://kagent.dev/) aborda esse desafio diretamente pela camada de infraestrutura. Em vez de ser apenas mais um framework Python ou ferramenta visual no estilo arrastar-e-soltar, o kagent transforma as operações de agentes em **Custom Resource Definitions (CRDs)** nativos do Kubernetes.

Orquestrado pelo kagent, o substrato de execução chamado **Agent Substrate** roda cada agente em seu próprio sandbox isolado, colocando-o em modo de espera quando ocioso e acordando-o em até **150ms**.

![kagent executando agentes de IA nativamente no Kubernetes via CRDs e sandboxes do Agent Substrate](/img/blog/kagent-kubernetes-ai-agents/cover.png)

---

## Camada de Infraestrutura vs. Framework de Aplicação

A principal diferença conceitual a ser compreendida é:

> **O kagent é uma camada de infraestrutura (control plane e runtime) que implanta e gerencia agentes via CRDs do Kubernetes, enquanto a maioria das alternativas são frameworks no nível de aplicação ou plataformas low-code.**

Na verdade, o kagent não foi concebido para substituir frameworks de lógica de agentes como **Google ADK**, **LangGraph** ou **CrewAI**. Ele foi projetado para rodá-los. O Google ADK atua como o motor de execução padrão embutido, enquanto agentes personalizados construídos com outros frameworks podem ser hospedados dentro dos ambientes de runtime do kagent usando fluxos de containers convencionais.

```
+-------------------------------------------------------------------+
|                        Platform Ops / GitOps                      |
|                  (kubectl, ArgoCD, Flux, Helm)                    |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                        kagent Control Plane                       |
|   - Agent CRDs (Agent, ModelConfig, MCPServer)                    |
|   - Kubernetes RBAC, OpenTelemetry, Istio mTLS                    |
+---------------------------------+---------------------------------+
                                  |
                  +---------------+---------------+
                  |                               |
                  v                               v
+-------------------------------+   +-------------------------------+
|     Agent Substrate Sandbox   |   |     Agent Substrate Sandbox   |
|   - Fronteira gVisor / microVM|   |   - Fronteira gVisor / microVM|
|   - Wake após espera (<150ms) |   |   - Wake após espera (<150ms) |
|   - Runtime: Google ADK /     |   |   - Ferramentas MCP nativas:  |
|     LangGraph / CrewAI        |   |     K8s, Istio, Helm, Prom    |
+-------------------------------+   +-------------------------------+
```

---

## Comparativo Direto

Para entender onde o kagent se posiciona no ecossistema moderno de agentes de IA, analise a matriz comparativa abaixo:

| Funcionalidade / Dimensão | **kagent** | **Asya** | **Google ADK** | **LangGraph** | **CrewAI** | **Dify / n8n** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Camada Primária** | Control Plane & Runtime Kubernetes | Actor Mesh no Kubernetes | SDK de Aplicação | SDK de Aplicação | SDK de Aplicação | App Visual / Plataforma de Fluxos |
| **Como Você Constrói** | CRDs declarativos em YAML (`Agent`, `ModelConfig`) | CRDs em YAML (`AsyncActor`) + handlers Python | Código (Python, Go, Java, TS, Kotlin) | Código (Python, TS) | Código (Python) | Interface web arrastar-e-soltar |
| **Modelo de Execução** | Controller reconcilia sandboxes; roda motor ADK | Filas assíncronas + autoscaling KEDA | Árvores e fluxos multiagente hierárquicos | Grafos cíclicos direcionados (DAGs) com estado | "Crews" e fluxos baseados em papéis | Pipelines de execução por nós |
| **Ferramentas e Protocolos** | MCP nativo (CRDs `MCPServer`) + protocolo A2A | Atores atuam como ferramentas/passos | Suporte nativo a MCP e A2A | Funções customizadas Python/TS + MCP | Ferramentas customizadas + MCP | Centenas de conectores SaaS pré-moldados |
| **Operação de Infraestrutura** | K8s RBAC, OpenTelemetry, Istio/mesh, isolamento em sandbox | Roteamento por fila, scale-to-zero via KEDA | Estado de sessão, CLI, UI de dev local | Checkpointing, depuração com time-travel | Delegação de tarefas e memória | Autenticação, endpoints de API, UI de RAG |

---

## Diferenças Arquiteturais Relevantes

### 1. kagent vs. Asya (Infraestrutura Kubernetes)
Ambos os projetos utilizam CRDs do Kubernetes, mas resolvem problemas de escala diferentes:
- **O kagent é centrado no agente:** Ele provisiona runtimes dedicados (deployments ou sandboxes baseados em gVisor) para agentes conversacionais e interativos, incluindo ferramentas MCP prontas para SRE — como Kubernetes API, Istio, Helm e Prometheus.
- **O Asya é centrado no pipeline:** Ele trata etapas de IA como handlers assíncronos e sem estado conectados por filas de mensagens (RabbitMQ, SQS, Pub/Sub) com escala até zero (scale-to-zero) via KEDA.

### 2. kagent vs. Google ADK (Runtime vs. SDK)
O Google ADK (Agent Development Kit) é o motor de execução padrão embutido no kagent. Quando usado isoladamente, o Google ADK exige programar classes de agentes em código e configurar infraestrutura manualmente. O kagent encapsula esse motor em um operador do Kubernetes, permitindo que engenheiros de plataforma gerenciem modelos, chaves de API, servidores MCP e ciclos de vida de agentes de forma declarativa via `kubectl` e GitOps.

### 3. kagent vs. LangGraph & CrewAI (Camada de Operações vs. Camada de Lógica)
- O **LangGraph** oferece controle refinado sobre máquinas de estado, loops e aprovação humana (human-in-the-loop).
- O **CrewAI** foca na colaboração ágil entre agentes estruturados por papéis definidos.

Nenhum dos dois resolve isolamento de pods no Kubernetes, mTLS via service mesh ou RBAC de cluster nativamente. Por isso, equipes costumam desenvolver a inteligência e o raciocínio no LangGraph ou CrewAI e hospedá-los dentro do runtime do kagent ("bring-your-own-agent") para governança operacional e segurança unificada.

### 4. kagent vs. Dify & n8n (GitOps/DevOps vs. Interface Low-Code)
Embora o kagent forneça uma interface web para inspecionar execuções e interagir com agentes, seu foco principal é atender engenheiros de plataforma operando infraestrutura como código (IaC). O **Dify** e o **n8n** são focados em prototipagem rápida e conexão de LLMs a ferramentas SaaS corporativas (Slack, Notion, CRMs) sem necessidade de gerenciar manifests YAML ou operadores Kubernetes.

---

## Quando Escolher Cada Solução

- **Escolha o kagent** se você precisa executar agentes de IA nativamente no Kubernetes com GitOps, exige isolamento seguro em sandbox (tempo de suspensão/retorno sub-150ms), precisa de ferramentas de SRE/cluster embutidas (Prometheus, Helm, Istio) ou busca governança centralizada com A2A e MCP.
- **Escolha o Asya** se o seu foco principal forem pipelines assíncronos de alto throughput, processamento em lote com filas de mensagens e scale-to-zero com KEDA.
- **Escolha o Google ADK, LangGraph ou CrewAI** se você for um desenvolvedor de aplicação focado na engenharia de prompts, loops complexos de raciocínio ou colaboração em código poliglota.
- **Escolha o Dify ou n8n** se equipes de produto e operações precisarem criar fluxos visuais automatizados e integrar ferramentas SaaS de forma rápida e sem código.

---

## Conclusão

Com os agentes de IA deixando de ser experimentos locais e se tornando componentes críticos em produção, o Kubernetes consolida-se como a plataforma ideal para orquestrar isolamento, rede e governança. Ao aliar CRDs declarativos com o sandboxing do Agent Substrate e suporte ao protocolo MCP, o kagent oferece aos times de engenharia de plataforma uma base robusta para operar agentes autônomos em escala cloud-native.
