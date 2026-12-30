"""Data models and schema definitions for Spot Edit application."""

from .schema import (
    # Core models (used by both Path 1 & Path 2)
    Field,
    FieldModel,  # Alias for Field (backward compatibility)
    Template,
    # Field structures
    Position,
    # AI Service models (Path 2)
    FieldUpdate,
    ParsedUpdate,
    # API Request models (Path 3)
    TemplateCreateRequest,
    TemplateUpdateRequest,
)

__all__ = [
    # Core models
    "Field",
    "FieldModel",
    "Template",
    # Field structures
    "Position",
    # AI Service models
    "FieldUpdate",
    "ParsedUpdate",
    # API Request models
    "TemplateCreateRequest",
    "TemplateUpdateRequest",
]
