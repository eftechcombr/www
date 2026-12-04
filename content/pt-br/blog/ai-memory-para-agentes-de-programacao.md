---
title: "Agentes de programação precisam de memória de projeto, não apenas de mais contexto"
description: "Veja como o ai-memory captura, consolida, recupera e transfere contexto entre sessões de agentes de programação — e por que a continuidade ajuda em implantações."
summary: "Uma nova sessão com um agente de programação muitas vezes começa sem as decisões, restrições ou tarefas pendentes da anterior. Este guia explica o fluxo do ai-memory, usa a implantação containerizada do GLPI da EF-TECH como exemplo e aborda instalação e limites de privacidade."
date: 2026-12-03
draft: false
tags: ["ai-agents", "developer-tools", "glpi", "containers", "open-source"]
categories: ["infraestrutura"]
featureimage: "/img/blog/ai-memory-coding-agents/cover.png"
featureimagecaption: "Um wiki compartilhado de projeto leva contexto útil de uma sessão de agente para a próxima."
---

Um agente de programação pode ser produtivo em uma sessão e, ainda assim, começar a seguinte do zero. A conversa anterior talvez contenha uma decisão importante, mas a próxima sessão — ou outro agente — não sabe automaticamente por que uma implantação usa determinado cache, qual etapa de migração precisa vir primeiro ou o que ficou pendente.

O [ai-memory](https://aimemory.sh/) trata desse problema de continuidade mantendo o contexto do projeto fora da conversa de um agente específico. Ele armazena notas legíveis em Markdown em um wiki versionado com Git, para que agentes de programação compatíveis possam registrar o trabalho, encontrar contexto relevante depois e transferir tarefas inacabadas para outra sessão.

![Ilustração de agentes de programação compartilhando memória de projeto e contexto de implantação](/img/blog/ai-memory-coding-agents/cover.png)

## Da atividade da sessão à memória útil do projeto

O fluxo tem quatro etapas:

| Etapa | O que acontece |
| --- | --- |
| **Captura** | Hooks dos agentes registram prompts e observações limitadas das ferramentas durante uma sessão. Credenciais reconhecidas são removidas, mas os filtros podem deixar passar texto sensível. |
| **Consolidação** | As observações da sessão podem virar uma página legível em Markdown no wiki do projeto. |
| **Recuperação** | Uma sessão futura recebe um resumo e pode pesquisar páginas e observações salvas em busca de contexto relevante. |
| **Transferência** | Uma sessão pode deixar para o próximo agente um resumo do que foi concluído, do que falhou e das perguntas em aberto. Apenas uma sessão pode reivindicar a transferência. |

Isso é diferente de manter uma transcrição de conversa cada vez maior. O objetivo é preservar fatos úteis do projeto e tarefas pendentes em um formato que possa ser inspecionado, pesquisado e corrigido. O fluxo padrão de memória não exige uma chave de API de modelo de linguagem na nuvem; o agente ainda pode precisar da própria conta e configuração de provedor.

## Por que implantações se beneficiam da continuidade

Considere uma [implantação containerizada do GLPI](https://github.com/eftechcombr/glpi). O projeto documenta tanto um caminho com Docker Compose quanto outro com Kubernetes gerenciado por Helm. As dependências não são idênticas: a stack do Compose usa MariaDB e Redis, enquanto o chart Helm usa MariaDB e Valkey. A inicialização também segue uma ordem: a configuração do banco de dados e dos diretórios acontece antes dos serviços da aplicação.

Esses detalhes importam quando um agente recebe a tarefa de atualizar um chart, diagnosticar a inicialização ou revisar uma mudança de versão. Uma memória útil do projeto pode preservar o caminho de implantação aplicável, as restrições já verificadas, as tentativas que falharam e a próxima etapa de validação. Assim, a sessão seguinte tem por onde começar sem tratar notas antigas como verdades incontestáveis.

Por exemplo, uma transferência para uma tarefa de implantação deve deixar o estado explícito:

```text
Concluído: revisei os valores do Helm e identifiquei a dependência de cache.
Verificado: a configuração do Compose usa um serviço de cache separado.
Pendente: conferir o job de banco de dados pós-upgrade do chart antes de propor o rollout.
Próximo passo: inspecionar os arquivos atuais do repositório e validar o chart renderizado.
```

Os detalhes de uma transferência real devem vir do trabalho que foi efetivamente realizado. Notas recuperadas podem estar incompletas ou desatualizadas; por isso, confira decisões importantes no repositório e na configuração atual da implantação.

## Início rápido

O projeto documenta este fluxo básico para Linux e macOS:

```bash
# Instale a ferramenta de linha de comando do ai-memory
curl -fsSL https://github.com/akitaonrails/ai-memory/releases/latest/download/install.sh | sh

# Configure o serviço local e conecte os agentes detectados
ai-memory setup

# Inicie um agente pelo ai-memory
ai-memory run claude
```

O instalador compara a versão baixada com o checksum publicado. A configuração padrão é local à máquina; o fluxo de setup ajuda a conectar os agentes compatíveis. Consulte o [guia de instalação](https://aimemory.sh/install/) para detalhes e opções atuais de cada plataforma.

Para compartilhar memória entre máquinas, conecte-as a um único servidor. Essa memória fica disponível enquanto o servidor estiver acessível. Eventos de hooks offline aguardam localmente a entrega, mas dois servidores separados não replicam os dados um do outro.

## Cuidados importantes

Contexto persistente só é útil quando seus limites são conhecidos:

1. **Revise o que é capturado.** A remoção de credenciais ajuda, mas não é garantia: os filtros podem deixar passar texto sensível. Evite colocar segredos deliberadamente em prompts ou notas e revise os [controles de captura e exclusão](https://aimemory.sh/security/#controls) do projeto.
2. **Trate notas recuperadas como evidências, não como autoridade.** Confirme instruções importantes, suposições de versão e decisões de implantação nos arquivos-fonte atuais.
3. **Mantenha a memória no escopo do projeto.** Notas do projeto preservam restrições locais; preferências entre projetos devem se limitar a hábitos realmente reutilizáveis.
4. **Use uma transferência para o trabalho inacabado.** Registre o que mudou, o que falhou, o que falta e o que deve ser verificado em seguida.

A ideia principal não é fazer o agente lembrar de tudo. É preservar contexto confiável e pesquisável suficiente para que uma sessão nova retome o trabalho sem repetir toda a investigação — e ainda confira os fatos antes de agir.

Na EF-TECH, trabalhamos com implantações containerizadas do GLPI e infraestrutura cloud-native. Conheça nossa [solução GLPI](/pt-br/produtos/glpi/) ou [fale conosco](/pt-br/contato/) para conversar sobre seu ambiente. Para mais artigos, visite o [blog da EF-TECH](/pt-br/blog/).

## Referências

- [Projeto ai-memory](https://github.com/akitaonrails/ai-memory)
- [Guia de instalação do ai-memory](https://aimemory.sh/install/)
- [Arquitetura de recuperação do ai-memory](https://aimemory.sh/architecture/#retrieval)
- [Controles de captura e exclusão do ai-memory](https://aimemory.sh/security/#controls)
- [Repositório EF-TECH de implantação containerizada do GLPI](https://github.com/eftechcombr/glpi)
- [Projeto GLPI](https://glpi-project.org/)
