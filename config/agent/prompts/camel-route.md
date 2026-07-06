---
description: Generate a Java Endpoint DSL route file for Camel Main 4.18.x
argument-hint: "<route-name>"
---
Create a Java Camel route file for Camel Main 4.18.x using the Endpoint DSL (`EndpointRouteBuilder`).

Class name: `${1}Route` (assume the route name is PascalCase).

Requirements:
- No package declaration
- No annotations
- Include the Endpoint DSL import (`org.apache.camel.builder.endpoint.EndpointRouteBuilder`)
- Extend `EndpointRouteBuilder`
- Implement `public void configure() throws Exception`
- Add a Javadoc class comment with the route name and a short description
- Generate a skeleton with placeholders for the source endpoint, any processing steps, and the target endpoint
- Happy path only; do not include error handling, DLQ, or `onException`

Use the following route details as guidance if provided; otherwise leave TODO placeholders:
${@:2}

Output only the Java file content.
