# Architecture

Current implementation: CLI → diagnostic report. No model is connected.

Proposed design:

```mermaid
flowchart TD
  UI[CLI or voice interface] --> Core[Assistant core]
  Core --> Policy[Permission checks]
  Policy --> Tools[Approved tools]
  Core --> Providers[Model adapters]
  Core --> Memory[User-controlled memory]
```

- Core: route requests and coordinate tasks.
- Providers: optional local and cloud model adapters, with explicit configuration.
- Memory: opt-in persistence, export and deletion.
- Tools: least-privilege actions and explicit confirmation for sensitive changes.
- Interfaces: Portuguese and English, with accessible text and voice options.

Each module should have independent tests. These are design goals, not deployed features.
