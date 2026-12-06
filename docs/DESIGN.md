# System Design (`docs/DESIGN.md`)

## 1. Problem & Scope
Describe the problem boundaries, SLAs, and non-goals for `<PROJECT_NAME>`.

## 2. Architecture & Data Flow
```text
[Input / Ingestion] -> [Domain Logic / Model] -> [Storage / API Output]
```

## 3. Security & Data Integrity
- Secrets loaded strictly from environment variables.
- Train/validation/test splits strictly isolated against leakage.
