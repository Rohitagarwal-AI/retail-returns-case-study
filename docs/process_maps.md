# Product Return Process Maps

This is a self-initiated case study with no interviews or company process documents. The current state below is an **illustrative hypothesis** based on a common manual counter workflow. It is not presented as an observed process. Validate it with associates and managers before using it for a real store. The improved state is a proposal.

## Illustrative current state

```mermaid
flowchart TD
    A[Customer asks to return an item] --> B[Associate checks receipt and policy]
    B --> C{Eligible under policy?}
    C -->|No| D[Explain the decision to customer]
    D --> E[Close request]
    C -->|Yes| F[Associate records details manually]
    F --> G{Policy exception or unclear case?}
    G -->|Yes| H[Ask manager for a decision]
    G -->|No| I[Process refund or exchange]
    H --> J{Manager approves?}
    J -->|No| D
    J -->|Yes| I
    I --> K[Move item to a holding area]
    K --> L[Inventory update may happen later]
    L --> E
```

## Proposed improved state

```mermaid
flowchart TD
    A[Customer asks to return an item] --> B[Associate finds the sale]
    B --> C[Capture reason, condition, and requested outcome]
    C --> D{Policy check passes?}
    D -->|No| E[Show reason and explain next step]
    E --> F[Record outcome and close request]
    D -->|Yes| G{Standard case?}
    G -->|No| H[Send case to manager with context]
    H --> I{Manager approves?}
    I -->|No| E
    I -->|Yes| J[Create return reference]
    G -->|Yes| J
    J --> K[Complete refund or exchange]
    K --> L[Set item disposition: restock, inspect, or hold]
    L --> M[Update return status and inventory]
    M --> N[Give customer confirmation]
    N --> F
```

## Main change

The proposal adds structured information, a clear exception path, a reference ID, and an explicit inventory disposition. It aims to make handoffs easier to follow. Actual time savings or customer impact would need to be measured in a real pilot.
