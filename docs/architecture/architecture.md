# RIMora Vision - Technical Architecture

## 1. Architecture Style

Layered Modular Monolith with an AI Processing Pipeline.

The application is organized into specialized modules with clearly
defined responsibilities.

## 2. Architectural Layers

### Presentation Layer

- Streamlit user interface.
- Image upload.
- Measurement input.
- Results visualization.
- Pattern download.

### Business Logic Layer

- Image preprocessing.
- Garment classification.
- Garment segmentation.
- Feature extraction.
- Sewing pattern generation.

### Infrastructure Layer

- Dataset management.
- AI model storage and loading.
- File management.
- SVG and PDF export.

## 3. Project Structure

| Directory | Responsibility |
|---|---|
| app/ | Streamlit user interface |
| src/ | Application source code |
| data/ | Datasets and annotations |
| models/ | AI model storage |
| notebooks/ | Experiments and data analysis |
| tests/ | Automated tests |
| outputs/ | Generated sewing patterns |
| docs/ | Technical documentation |

## 4. Source Code Modules

| Module | Responsibility |
|---|---|
| preprocessing | Image preparation |
| classification | Garment recognition |
| segmentation | Garment segmentation |
| feature_extraction | Garment feature extraction |
| pattern_generation | Customized pattern generation |
| export | SVG and PDF export |
| utils | Shared utility functions |

## 5. Target Processing Pipeline

```mermaid
flowchart TD
    A[Garment Image] --> B[Image Preprocessing]
    B --> C[Garment Classification]
    C --> D[Garment Segmentation]
    D --> E[Feature Extraction]
    E --> F[Pattern Generation]
    M[User Measurements] --> F
    F --> G[SVG / PDF Export]
    G --> H[Results Visualization]
```

## 6. Design Principles

- Single Responsibility Principle (SRP).
- Separation of Concerns (SoC).
- Modular design.
- Maintainability.
- Testability.
- Reproducibility.

## 7. Testing Strategy

- Unit tests for individual modules.
- Integration tests for module interactions.
- Pytest for automated test execution.

The initial smoke test was successfully executed.

## 8. Version Control Strategy

- main: stable project version.
- develop: development integration branch.
- feature/*: new features.
- chore/*: technical configuration and maintenance.

## 9. Implementation Status

The initial project architecture has been created.

The Python environment, module structure, Streamlit application
structure and initial automated test infrastructure are validated locally.

The AI algorithms and sewing pattern generation features
are not yet implemented.

This architecture describes both the current project structure
and the planned application behavior.
