---
title: "Adicione verificações de segurança com Trivy ao GitHub Actions"
description: "Um guia prático para verificar imagens de contêiner, sistemas de arquivos e configurações com a GitHub Action oficial do Trivy, publicar resultados SARIF e definir um bloqueio explícito no CI."
summary: "O Trivy pode analisar imagens de contêiner, sistemas de arquivos e configurações no GitHub Actions. Veja como escolher o alvo, publicar resultados SARIF no GitHub Code Scanning e, principalmente, definir exit-code explicitamente quando os achados devem falhar o workflow."
date: 2026-12-04
draft: false
tags: ["trivy", "github-actions", "seguranca", "devsecops", "ci-cd", "containers"]
categories: ["infraestrutura"]
featureimage: "/img/blog/trivy-github-action/cover.png"
featureimagecaption: "O Trivy verifica uma imagem de contêiner como parte de um workflow de segurança no GitHub Actions."
---

Verificações de segurança são mais úteis quando executadas junto com o código e os artefatos que precisam proteger. A [GitHub Action oficial do Trivy](https://github.com/aquasecurity/trivy-action) integra o scanner Trivy, da Aqua Security, a um workflow. Com ela, é possível analisar uma imagem de contêiner, o sistema de arquivos do checkout ou arquivos de configuração.

Este guia aborda as decisões práticas: o que verificar, como publicar um relatório SARIF e como fazer a verificação bloquear o workflow quando essa for a política desejada. Os exemplos usam `aquasecurity/trivy-action@v0.36.0`, o release mais recente disponível quando este artigo foi preparado. Antes de adotar ou atualizar a action, consulte o [README atual do projeto](https://github.com/aquasecurity/trivy-action).

![Scanner de segurança Trivy verificando uma imagem de contêiner em um pipeline de CI](/img/blog/trivy-github-action/cover.png)

## Escolha o alvo antes de definir o bloqueio

O campo `scan-type` seleciona o tipo de alvo:

| Alvo | `scan-type` | Uso comum |
| --- | --- | --- |
| Imagem de contêiner | `image` | Inspecionar uma imagem criada ou obtida pelo workflow |
| Sistema de arquivos | `fs` | Verificar o checkout do repositório, incluindo dependências e arquivos |
| Configuração | `config` | Encontrar problemas em arquivos de configuração e infraestrutura como código |

Essas opções oferecem perspectivas diferentes sobre o risco, não são modos intercambiáveis. A verificação de imagem examina a imagem selecionada; a de sistema de arquivos analisa o caminho informado; a de configuração avalia a configuração no alvo. Escolha a opção que corresponde ao artefato ou estado do repositório que você quer verificar. É comum executar mais de um tipo em etapas diferentes do pipeline.

A entrada `scanners` seleciona os tipos de análise. Por exemplo, `vuln` e `secret` são seleções úteis para uma imagem ou sistema de arquivos, enquanto `misconfig` é pertinente a arquivos de configuração. A entrada `severity` pode limitar a severidade dos achados considerados. Consulte o [README da action](https://github.com/aquasecurity/trivy-action) para ver a lista completa de entradas e os valores aceitos atualmente.

## Verifique uma imagem de contêiner

Informe à verificação de imagem a referência gerada pelo build ou disponível em um registry. Substitua o exemplo pela tag imutável ou digest usado no seu workflow:

```yaml
- name: Verificar imagem da aplicação
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: image
    image-ref: ghcr.io/example/my-app:${{ github.sha }}
    scanners: vuln,secret
    severity: CRITICAL,HIGH
    format: table
    exit-code: '0'
```

Este exemplo solicita uma tabela legível por pessoas e define `exit-code` como `0`; portanto, os achados, por si só, não fazem o job falhar. Isso é útil durante a adoção ou revisão dos resultados, mas não representa uma política de bloqueio.

## Verifique arquivos do repositório e configurações

Para analisar o repositório após o checkout, use `scan-type: fs` e `scan-ref: .`. O exemplo abaixo solicita achados de vulnerabilidade ou segredo com severidade alta ou crítica:

```yaml
- name: Verificar sistema de arquivos do repositório
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: fs
    scan-ref: .
    scanners: vuln,secret
    severity: CRITICAL,HIGH
    format: table
    exit-code: '0'
```

As verificações de configuração usam uma invocação separada:

```yaml
- name: Verificar configurações
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: config
    scan-ref: .
    scanners: misconfig
    severity: CRITICAL,HIGH
    format: table
    exit-code: '0'
```

Comece com um caminho e uma seleção de scanners que correspondam ao repositório. Não presuma que uma análise de sistema de arquivos ou configuração substitui a análise da imagem final: cada uma cobre um alvo diferente.

## Publique um relatório SARIF no GitHub

SARIF é um formato legível por ferramentas que o GitHub Code Scanning pode exibir junto dos achados do repositório. O README da Trivy Action demonstra como gerar um arquivo SARIF e enviá-lo com a action de upload do GitHub. O workflow precisa da permissão `security-events: write` para esse envio:

```yaml
name: Verificação Trivy do sistema de arquivos

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read
  security-events: write

jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Verificar repositório e gerar SARIF
        uses: aquasecurity/trivy-action@v0.36.0
        with:
          scan-type: fs
          scan-ref: .
          scanners: vuln,secret
          severity: CRITICAL,HIGH
          format: sarif
          output: trivy-results.sarif
          exit-code: '0'

      - name: Enviar SARIF para o GitHub Code Scanning
          uses: github/codeql-action/upload-sarif@v4
        with:
          sarif_file: trivy-results.sarif
```

Este é um workflow de relatório: ele gera e envia os achados sem fazer com que os achados reprovem a etapa de verificação. A possibilidade de o GitHub receber e exibir o relatório também depende da disponibilidade e das políticas do Code Scanning no repositório e na organização.

## Encontrar achados não significa reprovar o workflow

Este é o ponto mais importante antes de depender da verificação no CI: **a entrada `exit-code` da Trivy Action tem valor padrão `0`**. A análise pode encontrar e exibir achados, mas ainda retornar sucesso. Para que os achados selecionados falhem a action, defina explicitamente um código de saída não zero:

```yaml
- name: Aplicar limite de vulnerabilidades
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: image
    image-ref: ghcr.io/example/my-app:${{ github.sha }}
    scanners: vuln
    severity: CRITICAL,HIGH
    format: table
    exit-code: '1'
```

Neste exemplo, o limite de severidade escolhido é combinado a `exit-code: '1'`. Assim, achados que correspondam aos filtros fazem a etapa retornar falha. Ajuste severidade e seleção de scanners à política da equipe; simplesmente adicionar a action não cria um controle bloqueante.

Tanto o relatório quanto a aplicação da política devem ser intencionais. Uma equipe pode primeiro publicar relatórios com código de saída zero para entender a situação atual e, depois, introduzir um bloqueio não zero quando definir quais achados devem impedir merges. Se você precisar tanto de SARIF quanto de bloqueio, planeje a ordem das etapas e o tratamento de falhas para que o relatório ainda seja enviado quando a verificação encontrar algo que acione o gate.

## Algumas notas operacionais

- **Verifique o artefato que você quer proteger.** Na análise de imagens, aponte o Trivy para a imagem criada para aquela revisão, e não para uma referência de imagem diferente ou mutável.
- **Escolha a versão da action conscientemente.** Este artigo usa a tag de release exibida nos exemplos oficiais consultados durante sua preparação. Confira os releases upstream antes de atualizar; organizações que exigem referências imutáveis podem fixar um SHA de commit verificado conforme sua política.
- **Entenda as entradas.** `severity` filtra pela severidade dos achados; `scanners` seleciona famílias de scanners; `vuln-type` e outras entradas ajustam o comportamento. Consulte o README da action em vez de copiar opções sem confirmar o significado atual.
- **Considere o cache.** A action documenta suporte a cache integrado. Trate o cache como uma otimização e consulte as instruções upstream se precisar personalizar seu comportamento.
- **Introduza bloqueios com limites claros.** Relatório de verificação e política de bloqueio são decisões separadas. Comece com um escopo definido, revise o que a análise encontra e então configure o comportamento de saída de acordo com a política.

## Referências

- [README oficial da Trivy GitHub Action](https://github.com/aquasecurity/trivy-action)
- [Documentação de CI/CD do Trivy](https://trivy.dev/docs/latest/ecosystem/cicd/)
- [GitHub SARIF upload action](https://github.com/github/codeql-action)

Este é um guia geral de integração baseado na documentação oficial do Trivy. Ele não descreve um pipeline ou uma implantação específica da EF-TECH.
