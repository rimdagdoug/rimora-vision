# RIMora Vision

## Overview

RIMora Vision is an AI-powered project designed to recognize garments
from fashion images and generate customized sewing patterns using
computer vision and deep learning.

## Project Objectives

- Recognize garment categories.
- Segment garment components.
- Extract garment features.
- Generate customized sewing patterns from user measurements.
- Export patterns in SVG and PDF formats.

## Architecture

The project follows a layered modular monolith architecture
with an AI processing pipeline.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Deep learning |
| Torchvision | Computer vision and pretrained models |
| OpenCV | Image preprocessing and analysis |
| Pillow | Image manipulation |
| NumPy | Numerical computations |
| Pandas | Data analysis |
| Streamlit | User interface |
| SVGwrite | SVG pattern generation |
| ReportLab | PDF export |
| Pytest | Automated testing |
| Git / GitHub | Version control |

## Installation

### Prerequisites

- Python 3.12
- Git

### Clone the repository

```bash
git clone https://github.com/rimdagdoug/rimora-vision.git
cd rimora-vision
```

### Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## Run the application

```powershell
python -m streamlit run app/main.py
```

## Run tests

```powershell
python -m pytest -v
```

## Documentation

- [Documentation index](docs/README.md)
- [Technical architecture](docs/architecture/architecture.md)

## Development Status

The project is currently under development.

The Python environment, modular architecture, Streamlit structure
and initial pytest test structure have been prepared.

Garment recognition, segmentation and sewing pattern generation
features are planned and not yet implemented.

## Author

Rim Dagdoug - Software Engineer
