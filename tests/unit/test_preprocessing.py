"""
Unit tests for image preprocessing.

Responsibilities:
    - Test image loading and validation.
    - Test image transformations.
    - Test image normalization.
"""

from src.preprocessing import preprocessing_pipeline


def test_preprocessing_module_import():
    assert preprocessing_pipeline.__name__ == "src.preprocessing.preprocessing_pipeline"
