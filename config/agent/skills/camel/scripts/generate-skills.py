#!/usr/bin/env python3
"""Generate Apache Camel LLM skills for pi from the components index and sitemap."""

import re
from pathlib import Path

SKILLS_ROOT = Path.home() / ".pi" / "agent" / "skills" / "camel"
COMPONENTS_INDEX = "/tmp/camel-components-index.md"
SITEMAP = "/tmp/sitemap-components.md"
LANG_INDEX = "/tmp/camel-languages-index.md"
DF_INDEX = "/tmp/camel-dataformats-index.md"
OTHERS_INDEX = "/tmp/camel-others-index.md"

COMPONENT_DOC_BASE = "https://camel.apache.org/components/next"
EIP_DOC_BASE = "https://camel.apache.org/components/next/eips"
LANG_DOC_BASE = "https://camel.apache.org/components/next/languages"
DF_DOC_BASE = "https://camel.apache.org/components/next/dataformats"
OTHERS_DOC_BASE = "https://camel.apache.org/components/next/others"


def to_kebab(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = s.strip("-")
    s = re.sub(r"-+", "-", s)
    return s


def sanitize_name(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9-]+", "-", s)
    s = s.strip("-")
    s = re.sub(r"-+", "-", s)
    if len(s) > 64:
        s = s[:64].rstrip("-")
    return s


def make_component_skill(name: str, scheme: str, artifact: str, support: str, since: str, description: str) -> tuple[str, str]:
    doc_url = f"{COMPONENT_DOC_BASE}/{scheme}-component.md"
    skill_name = sanitize_name(f"camel-{scheme}")
    short_desc = f"Apache Camel {name} component. {description} Use when building routes with the {scheme}:// endpoint."
    if len(short_desc) > 1024:
        short_desc = short_desc[:1020] + "..."
    support_note = f"Support level: {support}." if support else ""
    since_note = f"Available since Camel {since}." if since else ""
    dep_note = f"Add dependency `{artifact}` to use this component." if artifact else ""
    return f"""---
name: {skill_name}
description: {short_desc}
license: Apache License 2.0
compatibility: Apache Camel 4.x (next). {support_note} {since_note}
metadata:
  type: component
  camel-scheme: {scheme}
  artifact: {artifact}
  support: {support}
  since: {since}
  docs: {doc_url}
---

# Apache Camel {name} Component

This skill covers the **{name}** Camel component (`{scheme}`).

## When to use

Use this skill when the user asks about:
- The `{scheme}` endpoint in Camel
- Sending messages to `{scheme}:` or consuming from `{scheme}:`
- Configuration, URI options, dependencies, or examples for `{name}`

## Official documentation

Always prefer the official docs for parameter-level details:

- Markdown: [{doc_url}]({doc_url})
- Replace `.md` with `.html` for the web version.

## Quick reference

- **Scheme / URI prefix:** `{scheme}`
- **Artifact:** `{artifact}`
- **Support level:** {support}
- **Since:** {since}
- **Summary:** {description}

{dep_note}

## YAML DSL guidance

```yaml
# Example placeholder — replace with real options from the docs
- route:
    from:
      uri: {scheme}:endpoint
      steps:
        - log:
            message: "${{body}}"
```

For exact URI syntax and options, consult the official documentation above or use the Camel MCP server (`camel mcp`) to validate endpoints.

## Recommended behavior

1. Ask for the target Camel version and runtime (Spring Boot, Quarkus, or CLI) if not known.
2. Prefer YAML DSL unless the user asks for Java or XML.
3. Validate generated routes with the Camel MCP server or the YAML DSL JSON schema.
4. Mention the required `{artifact}` dependency if it is not part of `camel-core`.
""", skill_name


def make_eip_skill(name: str, slug: str) -> tuple[str, str]:
    doc_url = f"{EIP_DOC_BASE}/{slug}.md"
    skill_name = sanitize_name(f"camel-eip-{to_kebab(name)}")
    short_desc = f"Apache Camel Enterprise Integration Pattern: {name}. Use when designing routes that need the {name} pattern."
    if len(short_desc) > 1024:
        short_desc = short_desc[:1020] + "..."
    return f"""---
name: {skill_name}
description: {short_desc}
license: Apache License 2.0
compatibility: Apache Camel 4.x (next)
metadata:
  type: eip
  camel-eip: {name}
  docs: {doc_url}
---

# Apache Camel EIP: {name}

This skill covers the **{name}** Enterprise Integration Pattern in Camel.

## When to use

Use this skill when the user asks about:
- The `{name}` pattern and how to implement it in Camel
- YAML/Java/XML syntax for `{name}`
- Trade-offs and common mistakes with `{name}`

## Official documentation

- Markdown: [{doc_url}]({doc_url})
- Replace `.md` with `.html` for the web version.

## Quick reference

- **EIP name:** {name}
- **Docs:** {doc_url}

## YAML DSL guidance

Use the official documentation for the exact YAML structure. A typical pattern looks like:

```yaml
- route:
    from:
      uri: direct:start
      steps:
        - {to_kebab(name)}:
            # options go here
```

## Recommended behavior

1. Explain the pattern in integration terms before showing Camel syntax.
2. Prefer YAML DSL unless the user asks for Java or XML.
3. Validate generated routes with the Camel MCP server or YAML DSL JSON schema.
4. Mention related EIPs when relevant (e.g., choice + otherwise, split + aggregate).
""", skill_name


def make_lang_skill(name: str, link: str, artifact: str, support: str, since: str, description: str) -> tuple[str, str]:
    doc_url = f"{LANG_DOC_BASE}/{link}"
    skill_name = sanitize_name(f"camel-lang-{to_kebab(name)}")
    short_desc = f"Apache Camel expression language: {name}. {description} Use when writing predicates or expressions in Camel routes."
    if len(short_desc) > 1024:
        short_desc = short_desc[:1020] + "..."
    lang_key = link[:-len("-language.md")]
    return f"""---
name: {skill_name}
description: {short_desc}
license: Apache License 2.0
compatibility: Apache Camel 4.x (next)
metadata:
  type: language
  camel-language: {name}
  camel-language-key: {lang_key}
  artifact: {artifact}
  support: {support}
  since: {since}
  docs: {doc_url}
---

# Apache Camel Language: {name}

This skill covers the **{name}** expression/predicate language in Camel.

## When to use

Use this skill when the user asks about:
- Writing expressions or predicates with `{name}`
- Using `{name}` inside EIPs like `choice`, `filter`, `setBody`, `transform`, etc.

## Official documentation

- Markdown: [{doc_url}]({doc_url})

## Quick reference

- **Language:** {name}
- **YAML key (usually):** `{lang_key}`
- **Artifact:** {artifact}
- **Support level:** {support}
- **Since:** {since}
- **Summary:** {description}

## YAML DSL guidance

```yaml
- route:
    from:
      uri: direct:start
      steps:
        - filter:
            {lang_key}: "some expression"
            steps:
              - log:
                  message: "matched"
```

## Recommended behavior

1. Prefer Simple language for basic headers/body access unless the payload demands another language.
2. Quote string literals and numeric options that the schema types as strings.
3. Validate generated routes with the Camel MCP server or YAML DSL JSON schema.
""", skill_name


def make_dataformat_skill(name: str, link: str, artifact: str, support: str, since: str, description: str) -> tuple[str, str]:
    doc_url = f"{DF_DOC_BASE}/{link}"
    skill_name = sanitize_name(f"camel-dataformat-{to_kebab(name)}")
    short_desc = f"Apache Camel data format: {name}. {description} Use when marshalling or unmarshalling data in Camel routes."
    if len(short_desc) > 1024:
        short_desc = short_desc[:1020] + "..."
    return f"""---
name: {skill_name}
description: {short_desc}
license: Apache License 2.0
compatibility: Apache Camel 4.x (next)
metadata:
  type: dataformat
  camel-dataformat: {name}
  artifact: {artifact}
  support: {support}
  since: {since}
  docs: {doc_url}
---

# Apache Camel Data Format: {name}

This skill covers the **{name}** data format in Camel.

## When to use

Use this skill when the user asks about:
- Converting to/from `{name}` payloads
- Using `marshal` / `unmarshal` with `{name}`
- Dependency and configuration questions for `{name}`

## Official documentation

- Markdown: [{doc_url}]({doc_url})

## Quick reference

- **Data format:** {name}
- **Artifact:** {artifact}
- **Support level:** {support}
- **Since:** {since}
- **Summary:** {description}

## YAML DSL guidance

The YAML key for this data format depends on the format (e.g., `json`, `avro`, `csv`, `jaxb`). Consult the official docs for the exact syntax. A generic skeleton is:

```yaml
- route:
    from:
      uri: direct:start
      steps:
        - unmarshal:
            <dataformat>: {{}}
        - marshal:
            <dataformat>: {{}}
```

## Recommended behavior

1. Ask whether the user needs to marshal (object → bytes) or unmarshal (bytes → object).
2. Mention the required `{artifact}` dependency if it is not part of `camel-core`.
3. Validate generated routes with the Camel MCP server or YAML DSL JSON schema.
""", skill_name


def make_other_skill(name: str, link: str, artifact: str, support: str, since: str, description: str) -> tuple[str, str]:
    doc_url = f"{OTHERS_DOC_BASE}/{link}"
    slug = link[:-len(".md")]
    skill_name = sanitize_name(f"camel-{slug}")
    short_desc = f"Apache Camel other component/guide: {name}. {description} Use when working with {name} in Camel."
    if len(short_desc) > 1024:
        short_desc = short_desc[:1020] + "..."
    support_note = f"Support level: {support}." if support else ""
    since_note = f"Available since Camel {since}." if since else ""
    dep_note = f"Add dependency `{artifact}` to use this." if artifact else ""
    return f"""---
name: {skill_name}
description: {short_desc}
license: Apache License 2.0
compatibility: Apache Camel 4.x (next). {support_note} {since_note}
metadata:
  type: other
  camel-other: {name}
  slug: {slug}
  artifact: {artifact}
  support: {support}
  since: {since}
  docs: {doc_url}
---

# Apache Camel Other: {name}

This skill covers the **{name}** Camel component/guide under Miscellaneous/Other Components.

## When to use

Use this skill when the user asks about:
- `{name}` in Camel
- Configuration, usage, dependencies, or examples for `{name}`

## Official documentation

- Markdown: [{doc_url}]({doc_url})
- Replace `.md` with `.html` for the web version.

## Quick reference

- **Name:** {name}
- **Slug:** {slug}
- **Artifact:** {artifact}
- **Support level:** {support}
- **Since:** {since}
- **Summary:** {description}

{dep_note}

## Recommended behavior

1. Prefer YAML DSL unless the user asks for Java or XML.
2. Validate generated routes with the Camel MCP server or the YAML DSL JSON schema.
3. Mention the required `{artifact}` dependency if it is not part of `camel-core`.
""", skill_name


def parse_components():
    items = []
    text = Path(COMPONENTS_INDEX).read_text()
    rows = re.findall(r"\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|", text)
    for display_name, link, artifact, support, since, description in rows:
        link = link.strip()
        if not link.endswith("-component.md"):
            continue  # skip summary pages like ai-summary.md
        scheme = link[:-len("-component.md")]
        items.append({
            "name": display_name.strip(),
            "scheme": scheme,
            "artifact": artifact.strip(),
            "support": support.strip(),
            "since": since.strip(),
            "description": description.strip(),
        })
    return items


def parse_table_index(path: str, suffix: str, require_metadata: bool = True):
    items = []
    text = Path(path).read_text()
    rows = re.findall(r"\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|", text)
    for display_name, link, artifact, support, since, description in rows:
        link = link.strip()
        if not link.endswith(suffix) or "summary" in link:
            continue
        # For languages/dataformats, skip sub-pages with no metadata; for others, keep guides
        if require_metadata and not artifact.strip() and not support.strip():
            continue
        items.append({
            "name": display_name.strip(),
            "link": link,
            "artifact": artifact.strip(),
            "support": support.strip(),
            "since": since.strip(),
            "description": description.strip(),
        })
    return items


def parse_others():
    items = []
    text = Path(OTHERS_INDEX).read_text()
    rows = re.findall(r"\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|", text)
    for display_name, link, artifact, support, since, description in rows:
        link = link.strip()
        if not link.endswith(".md"):
            continue
        items.append({
            "name": display_name.strip(),
            "link": link,
            "artifact": artifact.strip(),
            "support": support.strip(),
            "since": since.strip(),
            "description": description.strip(),
        })
    return items


def parse_eips():
    items = []
    text = Path(SITEMAP).read_text()
    urls = re.findall(r"^  (https://camel\.apache\.org/components/next/eips/([^/]+)\.md),", text, re.MULTILINE)
    seen = set()
    for url, slug in urls:
        if slug in ("enterprise-integration-patterns",):
            continue
        if slug in seen:
            continue
        seen.add(slug)
        name = slug.replace("-eip", "").replace("-", " ").title()
        items.append({
            "name": name,
            "slug": slug,
            "url": url,
        })
    return items


def write_skill(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


def main():
    SKILLS_ROOT.mkdir(parents=True, exist_ok=True)

    overview = """---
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
"""
    write_skill(SKILLS_ROOT / "SKILL.md", overview)

    components = parse_components()
    print(f"Parsed {len(components)} components")
    for c in components:
        content, skill_name = make_component_skill(**c)
        write_skill(SKILLS_ROOT / "components" / skill_name / "SKILL.md", content)

    eips = parse_eips()
    print(f"Parsed {len(eips)} EIPs")
    for e in eips:
        content, skill_name = make_eip_skill(e["name"], e["slug"])
        write_skill(SKILLS_ROOT / "eips" / skill_name / "SKILL.md", content)

    languages = parse_table_index(LANG_INDEX, "-language.md", require_metadata=True)
    print(f"Parsed {len(languages)} languages")
    for lang in languages:
        content, skill_name = make_lang_skill(**lang)
        write_skill(SKILLS_ROOT / "languages" / skill_name / "SKILL.md", content)

    dataformats = parse_table_index(DF_INDEX, "-dataformat.md", require_metadata=True)
    print(f"Parsed {len(dataformats)} data formats")
    for df in dataformats:
        content, skill_name = make_dataformat_skill(**df)
        write_skill(SKILLS_ROOT / "dataformats" / skill_name / "SKILL.md", content)

    others = parse_others()
    print(f"Parsed {len(others)} other/misc components")
    for o in others:
        content, skill_name = make_other_skill(**o)
        write_skill(SKILLS_ROOT / "others" / skill_name / "SKILL.md", content)

    print(f"Skills written to {SKILLS_ROOT}")
    print(f"  Components:   {len(components)}")
    print(f"  EIPs:         {len(eips)}")
    print(f"  Languages:    {len(languages)}")
    print(f"  Data formats: {len(dataformats)}")
    print(f"  Others:       {len(others)}")
    total = len(components) + len(eips) + len(languages) + len(dataformats) + len(others) + 1
    print(f"  Total (incl. overview): {total}")


if __name__ == "__main__":
    main()
