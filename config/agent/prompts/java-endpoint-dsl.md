---
description: Generate a Java Endpoint DSL route file for Apache Camel
argument-hint: "<component-scheme> [route-purpose]"
---

Create a complete Apache Camel Java route file using the **Endpoint DSL** (type-safe endpoint builders, not raw `from("uri")` strings).

**Context:**
- Component / endpoint scheme: ${1:-kafka}
- Route purpose: ${2:-consume events, transform them, and write to another endpoint}

**Requirements:**
1. Generate a `RouteBuilder` subclass with a descriptive name (e.g., `EventProcessingRoute`).
2. Use Endpoint DSL syntax: `from(<scheme>(...).option(...))` rather than plain URI strings. Include the correct static import for `org.apache.camel.builder.endpoint.dsl.<scheme>.<Scheme>EndpointBuilderFactory.<scheme>` if available.
3. In `configure()`, build the route according to the stated purpose. Use appropriate EIPs such as `choice()`, `when()`, `otherwise()`, `filter()`, `split()`, `aggregate()`, `transform()`, `process()`, `to()`, `log()` as needed.
4. Add production-ready error handling: at least one `onException(...)` block with `.handled(true)`, `.logRetryAttempted`, `.retryAttemptedLogLevel`, and a sensible dead-letter channel or `.to("log:...")`.
5. Add inline Java comments explaining the route flow and any non-obvious option choices.
6. Use Camel 4.x naming conventions and idioms. Prefer method chaining and fluent style.
7. If the route has a target endpoint, also express it with Endpoint DSL (`to(<otherScheme>(...).option(...))`).
8. End with a short, separate paragraph explaining how to register this route in a Camel application (Spring Boot, Quarkus, or standalone `Main`).

**Output:** Only the Java source file and the registration note. Do not wrap the code in Markdown fences unless required by the final destination.
