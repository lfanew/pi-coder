---
name: camel
description: Apache Camel integration framework overview. Use as the entry point for any Camel-related question; delegates to component, EIP, language, and data-format skills.
license: Apache License 2.0
compatibility: Apache Camel 4.x (next). Pi skills for components, EIPs, languages, and data formats.
metadata:
  type: overview
  docs: https://camel.apache.org/llms.txt
---

# Apache Camel Skills

This directory contains per-component, per-EIP, per-language, and per-data-format skills for Apache Camel.

## Structure

- `camel/components/<scheme>/SKILL.md` — one skill per Camel component (350+).
- `camel/eips/<pattern>/SKILL.md` — one skill per Enterprise Integration Pattern (EIP).
- `camel/languages/<language>/SKILL.md` — one skill per expression language.
- `camel/dataformats/<format>/SKILL.md` — one skill per data format.
- `camel/others/<slug>/SKILL.md` — one skill per other/miscellaneous component or guide.

## How to use

When a user asks about a specific Camel component, EIP, language, or data format, load the corresponding skill by name or path. The skill points to the official Markdown documentation and provides YAML DSL guidance.

## Core references

- All Camel docs: https://camel.apache.org/llms.txt
- Components index: https://camel.apache.org/components/next/index.md
- EIPs index: https://camel.apache.org/components/next/eips/enterprise-integration-patterns.md
- Languages index: https://camel.apache.org/components/next/languages/index.md
- Data formats index: https://camel.apache.org/components/next/dataformats/index.md
- YAML DSL schema: https://github.com/apache/camel/blob/main/dsl/camel-yaml-dsl/camel-yaml-dsl/src/generated/resources/schema/camelYamlDsl-canonical.json

## Recommended behavior for all Camel work

1. Prefer YAML DSL for new examples unless the user explicitly asks for Java or XML.
2. Validate generated routes with the Camel MCP server (`camel mcp`) or the YAML DSL JSON schema.
3. Ask about runtime, version, and constraints before giving detailed advice.
4. Consult the official Markdown docs for component options and parameters.
