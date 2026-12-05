---
title: "Add Trivy Security Scans to GitHub Actions"
description: "A practical guide to scanning container images, source files, and configuration with the official Trivy GitHub Action, publishing SARIF results, and setting an explicit CI gate."
summary: "Trivy can scan container images, filesystems, and configuration in GitHub Actions. Learn how to choose a scan target, publish SARIF to GitHub code scanning, and—critically—set exit-code explicitly when findings should fail a workflow."
date: 2026-12-04
draft: false
tags: ["trivy", "github-actions", "security", "devsecops", "ci-cd", "containers"]
categories: ["infrastructure"]
featureimage: "/img/blog/trivy-github-action/cover.png"
featureimagecaption: "Trivy scans a container image as part of a GitHub Actions security workflow."
---

Security scanning is most useful when it runs alongside the code and artifacts it is meant to protect. The official [Trivy GitHub Action](https://github.com/aquasecurity/trivy-action) brings Aqua Security's Trivy scanner into a workflow, where it can inspect a container image, a checked-out filesystem, or configuration files.

This guide covers the practical choices: what to scan, how to publish a SARIF report, and how to make a scan block a workflow when that is the intended policy. The examples use `aquasecurity/trivy-action@v0.36.0`, the latest release available when this article was prepared. Review the [current action README](https://github.com/aquasecurity/trivy-action) before adopting or upgrading it.

![Trivy security scanner inspecting a container image in a CI pipeline](/img/blog/trivy-github-action/cover.png)

## Choose the target before choosing the gate

The action's `scan-type` selects the kind of target:

| Target | `scan-type` | Typical use |
| --- | --- | --- |
| Container image | `image` | Inspect an image that the workflow built or pulled |
| Filesystem | `fs` | Check a repository checkout, including dependencies and files |
| Configuration | `config` | Find configuration and infrastructure-as-code issues |

These are different views of risk, not interchangeable modes. An image scan examines the selected image; a filesystem scan examines the path you give it; a configuration scan evaluates configuration in its target. Choose the one that matches the artifact or repository state you want to check. Teams often run more than one scan type at different points in the pipeline.

The `scanners` input selects the kinds of checks to perform. For example, `vuln` and `secret` are useful scanner selections for an image or filesystem, while `misconfig` is relevant to configuration. The `severity` input can narrow which findings are reported. Check the [action README](https://github.com/aquasecurity/trivy-action) for the full input list and current supported values.

## Scan a container image

Point an image scan at the image reference produced by your build or available from a registry. Replace the sample reference with the immutable tag or digest used by your own workflow:

```yaml
- name: Scan application image
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: image
    image-ref: ghcr.io/example/my-app:${{ github.sha }}
    scanners: vuln,secret
    severity: CRITICAL,HIGH
    format: table
    exit-code: '0'
```

This example requests a human-readable table and sets `exit-code` to `0`, so findings do not by themselves fail the job. That makes it useful while introducing a scan or reviewing its output, but it is not a blocking security policy.

## Scan repository files and configuration

For a checked-out repository, `scan-type: fs` and `scan-ref: .` target the workspace. An example that reports high and critical vulnerability or secret findings is:

```yaml
- name: Scan repository filesystem
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: fs
    scan-ref: .
    scanners: vuln,secret
    severity: CRITICAL,HIGH
    format: table
    exit-code: '0'
```

Configuration checks use a separate invocation:

```yaml
- name: Scan configuration
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: config
    scan-ref: .
    scanners: misconfig
    severity: CRITICAL,HIGH
    format: table
    exit-code: '0'
```

Start with the path and scanner selection that match the repository. Avoid assuming that a filesystem or configuration scan is a substitute for scanning the final image: each covers a different target.

## Publish a SARIF report to GitHub

SARIF is a machine-readable format that GitHub code scanning can display alongside repository findings. The Trivy Action README demonstrates writing a SARIF file and uploading it with GitHub's upload action. The workflow needs `security-events: write` permission for that upload:

```yaml
name: Trivy filesystem scan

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

      - name: Scan repository and create SARIF
        uses: aquasecurity/trivy-action@v0.36.0
        with:
          scan-type: fs
          scan-ref: .
          scanners: vuln,secret
          severity: CRITICAL,HIGH
          format: sarif
          output: trivy-results.sarif
          exit-code: '0'

      - name: Upload SARIF to GitHub code scanning
          uses: github/codeql-action/upload-sarif@v4
        with:
          sarif_file: trivy-results.sarif
```

This is a reporting workflow: it creates and uploads findings without making findings fail the scan step. GitHub's ability to accept and display the report also depends on repository and organization code-scanning availability and policy.

## Findings are not automatically a failing gate

This is the most important setting to understand before relying on a scan in CI: **the Trivy Action's `exit-code` input defaults to `0`**. A scan can discover and print findings, yet return success. To make selected findings fail the action, set a nonzero exit code explicitly:

```yaml
- name: Enforce the vulnerability threshold
  uses: aquasecurity/trivy-action@v0.36.0
  with:
    scan-type: image
    image-ref: ghcr.io/example/my-app:${{ github.sha }}
    scanners: vuln
    severity: CRITICAL,HIGH
    format: table
    exit-code: '1'
```

In this example, the chosen severity threshold is paired with `exit-code: '1'`, so matching findings cause the scan step to return a failure. Tune severity and scanner selection to your team's policy; do not assume that merely adding the action creates a blocking control.

Keep reporting and enforcement intentional. A team may first publish reports with a zero exit code to understand its baseline, then introduce an explicit nonzero gate after deciding which findings should block merges. If SARIF reporting and blocking are both required, plan the step ordering and failure behavior so the report is still uploaded when a gate detects findings.

## A few operational notes

- **Use the artifact you mean to protect.** For image scans, point Trivy at the image built for that revision rather than an unrelated or mutable image reference.
- **Keep the action version deliberate.** This article uses the release tag shown in the current official examples at preparation time. Review upstream releases before changing versions; organizations that require immutable action references can pin a verified commit SHA according to their policy.
- **Understand the inputs.** `severity` filters by finding severity; `scanners` selects scanner families; `vuln-type` and other inputs further configure behavior. Consult the action README rather than copying options without checking their current meanings.
- **Account for caching.** The action documents built-in cache support. Treat caching as an optimization and consult upstream instructions if you customize cache behavior.
- **Introduce gates with a clear threshold.** A scan report and a blocking policy are separate decisions. Start with a defined scope, review what the scan reports, then set the exit behavior that matches the policy.

## References

- [Official Trivy GitHub Action README](https://github.com/aquasecurity/trivy-action)
- [Trivy CI/CD documentation](https://trivy.dev/docs/latest/ecosystem/cicd/)
- [GitHub SARIF upload action](https://github.com/github/codeql-action)

This is a general integration guide based on the official Trivy documentation. It does not describe a specific EF-TECH pipeline or deployment.
