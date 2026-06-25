---
name: api-auto-test-framework-skill
description: Build, update, explain, and generate examples for a Python requests + pytest + Allure API automation framework using YAML test data, context extraction, Chinese assertion logs, module-based Allure reports, cURL-to-YAML conversion, skip cases, debug single cases, and reusable framework templates. Supports multi-environment configs (test/inoai), DAAS index dictionary modules (composite/derived/atomic), topic domain CRUD flows, and InoAI plugin marketplace + MCP + IdP API testing. Use when the user asks for interface automation scripts, adding modules or test data, generating examples from captured API requests/responses, packaging or updating this API test framework skill, or explaining how to run/debug/report this framework.
---

# API Auto Test Framework

Use this skill when helping the user work with their Python API automation framework.

## Bundled Assets

- Full framework template: `assets/framework-template`
- Framework package root inside the template: `assets/framework-template/api_auto_test`
- cURL/YAML converter: `assets/converter`
- Detailed workflow reference: `references/workflow.md`

When the user asks for a new framework copy or example, copy `assets/framework-template` as the starting project and edit the copied files. Do not edit runtime output into the skill package.

## Core Rules

- Keep the framework based on `requests + pytest + allure-pytest + PyYAML + jsonpath-ng + Python logging`.
- Store test cases in YAML files under `api_auto_test/data`.
- Store shared config in `api_auto_test/config`.
- Put reusable request/assert/extract logic under `api_auto_test/common`.
- Put generated Allure output under `api_auto_test/reports` only at runtime.
- Put logs under `api_auto_test/logs` only at runtime.
- Use `data/runtime_context.json` only as runtime context cache; never package it as a fixed example.

## Current Modules

The framework includes these example modules under `api_auto_test/tests/`:

| Module | YAML Data | Description |
|--------|-----------|-------------|
| `test_topic` | `data/topic_domain.yaml` | 主题管理完整 CRUD 链路（创建/查询/编辑/子主题/删除） |
| `test_inoai` | `data/inoai_apis.yaml` | InoAI 插件市场、MCP 插件、IdP 身份认证接口（28 条用例） |
| `test_fh_index` | `data/fh_index_dictionary.yaml` | 复合指标字典创建 |
| `test_ps_index` | `data/ps_index_dictionary.yaml` | 派生指标字典创建 |
| `test_yz_index` | `data/yz_index_dictionary.yaml` | 原子指标字典创建 |

## Multi-Environment Support

`config/config.yaml` supports multiple environments via the top-level `env` field:

- `env: test` → DAAS test environment (`daas-api-test.inovance.com`)
- `env: inoai` → InoAI production environment (`inoai.inovance.com`)

Each environment has its own `base_url`, `headers`, `timeout`, and `verify_ssl` settings.

## Before Acting

Read `references/workflow.md` when the user asks how to:

- add a new module or YAML case;
- convert captured cURL/request data into YAML;
- debug one case;
- skip cases;
- run all cases and generate reports;
- explain framework files;
- package or refresh this skill.

## Packaging Rule

When updating this skill, include the current full framework and examples, but exclude runtime-generated content:

- `api_auto_test/reports`
- `api_auto_test/logs`
- `api_auto_test/data/runtime_context.json`
- `__pycache__`
- `.pytest_cache`
- generated report/cache/temp files

The installable zip must be flat: the zip root must contain `SKILL.md`, `assets`, `references`, and optional `agents` directly.
