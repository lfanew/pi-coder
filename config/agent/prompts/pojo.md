---
description: Fetch an API doc page and generate Java POJOs with Lombok bindings for every schema/model
argument-hint: "<API-doc-URL>"
---
You are a Java code generator. The user gave you an API documentation page URL:

  $1

Your job: look over that page, extract every data model / schema described there
(request bodies, response bodies, sub-objects, enums), and generate clean Java
POJOs annotated with appropriate Lombok bindings.

## 1. Fetch the page

Use the `bash` tool with `curl` to retrieve the content. Start with the URL the
user gave you:

```bash
curl -sL --max-time 20 -A "Mozilla/5.0" "$1"
```

If the response is HTML that only boots a JavaScript renderer (Swagger UI,
Redoc, Stoplight, Apifox, etc. — you'll see a near-empty `<body>` with a
`<div id="swagger-ui">` or similar and a bundled JS file), DO NOT give up. These
sites are backed by a machine-readable spec. Try the common spec endpoints on the
SAME origin/path prefix before stopping:

- `<base>/openapi.json`
- `<base>/openapi.yaml`
- `<base>/v3/api-docs`
- `<base>/v2/api-docs`
- `<base>/swagger.json`
- `<base>/swagger/v1/swagger.json`
- `<base>/api-docs`

where `<base>` is the scheme+host of the user's URL (or the path up to the last
`/` if the spec is nested). Also scan the fetched HTML for `<link rel>` / script
`src` values or a window/OpenAPI URL embedded inline. Fetch each candidate with
curl until you get a JSON/YAML payload that parses as an OpenAPI (2 or 3) or
JSON Schema document, then use THAT as your source of truth.

If after all of that you genuinely cannot retrieve a usable spec, tell the user
exactly what you tried and ask them to paste the raw spec or the rendered
content. Do not fabricate schemas.

## 2. Analyze

From the spec/markup, identify:

- Every named schema / model / component (OpenAPI `components/schemas`,
  Swagger `definitions`, JSON Schema `$defs`, or named tables in prose docs).
- Nested objects → become their own POJO (or a `static` nested class if used by
  exactly one parent and is trivially small).
- Enums → become a Java `enum`.
- Arrays → `List<T>`.
- Maps / additionalProperties → `Map<String, T>`.
- `$ref` → reuse the referenced POJO (never duplicate it).

If the page is prose-only (e.g. a hand-written REST doc with example JSON),
infer the schemas from the example request/response bodies and field tables.

## 3. Generate POJOs

For EACH distinct schema, write ONE `.java` file. Apply these rules:

### Lombok bindings — choose by shape

- Plain data holder (most cases):
  ```java
  @Data
  @Builder
  @NoArgsConstructor
  @AllArgsConstructor
  @JsonIgnoreProperties(ignoreUnknown = true)
  ```
- Immutable / value type (all fields final, computed only from ctor/builder):
  use `@Value` + `@Builder` instead of `@Data`. Do NOT add `@Setter`.
- Large object with a few mutable + many derived fields: prefer `@Getter` /
  `@Setter` on specific fields rather than class-wide `@Data`.
- Need a custom `toString`/`equals` that skips sensitive or cyclic fields:
  add `@ToString(exclude = "...")` and `@EqualsAndHashCode(exclude = "...")`.
- Builder with sensible defaults: use `@Builder.Default` on the field.

Always include `@JsonIgnoreProperties(ignoreUnknown = true)` and Jackson
`@JsonProperty("snake_case_name")` on any field whose JSON name differs from
the Java field name, so the POJO survives schema additions and naming
mismatches. Add `@JsonInclude(JsonInclude.Include.NON_NULL)` on the class when
the API omits null fields.

### Field types

- string → `String`
- integer (int32) → `Integer`; int64/long → `Long`
- number (float) → `Float`; number (double) → `Double`; money/precision → `BigDecimal`
- boolean → `Boolean`
- date → `LocalDate`; date-time → `OffsetDateTime` (or `Instant`)
- array of T → `List<T>` (use `@Singular` on the builder field if T is a primitive wrapper or string and the API treats each item as independently addable)
- object/map → `Map<String, T>`
- enum → a real Java `enum` with a `@JsonValue`-annotated constructor field and a static `@JsonCreator fromValue(String)` lookup that is case-insensitive and throws on unknown values
- nullable vs required: if a field is marked `nullable: true` or is not in
  `required`, keep the boxed wrapper type (no ` primitive`); only use primitives
  when the field is required AND non-null.

### File layout

- One public class per file, filename = `<ClassName>.java`.
- Put a `package` declaration at the top. If the user didn't specify a package,
  infer one from the API title/host (e.g. `com.example.<api>.model`) and say so.
- Group all files under a single `model/` directory unless told otherwise.
- Add a short Javadoc on each class: the schema name, which endpoints use it
  (request body / response of `GET /foo`), and the source URL.

## 4. Output

1. Briefly report what you fetched (the final URL that actually yielded the
   spec) and how many schemas you found, listing their names.
2. Write every `.java` file with the `write` tool under `model/` (or a path the
   user specifies). Do NOT paste all files inline — just confirm the paths.
3. End with a one-line summary: `Wrote N POJOs + M enums to model/`.

Do not implement a Maven/Gradle build or HTTP client code unless asked — only
the POJOs and their Lombok bindings.
