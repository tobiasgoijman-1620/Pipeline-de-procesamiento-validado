from enum import Enum
from typing import List

from pydantic import BaseModel, Field


class NivelCriticidad(str, Enum):
    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


class ExtraccionTecnica(BaseModel):
    """Estructura validada que debe devolver el modelo."""

    tecnologias: List[str] = Field(
        description="Tecnologías, frameworks o servicios mencionados en el texto",
        min_length=1,
    )
    nivel_de_criticidad: NivelCriticidad = Field(
        description="Criticidad del problema descripto: baja, media o alta"
    )
    resumen_tecnico: str = Field(
        description="Resumen técnico del texto en una o dos oraciones",
        max_length=300,
    )