import logging

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate

from schemas import ExtraccionTecnica

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Sos un analista técnico. Extraé del texto las tecnologías mencionadas, "
        "el nivel de criticidad del problema y un resumen técnico breve. "
        "Usá únicamente información presente o razonablemente inferible del texto.",
    ),
    ("human", "{texto}"),
])

model = ChatAnthropic(model="claude-sonnet-4-6", temperature=0)

structured_model = model.with_structured_output(ExtraccionTecnica).with_retry(
    stop_after_attempt=3
)

chain = prompt | structured_model


async def process_text(text: str) -> ExtraccionTecnica | None:
    """Ejecuta el pipeline y devuelve el objeto validado, o None si falla."""
    logger.info("Procesando texto de %d caracteres", len(text))
    try:
        resultado = await chain.ainvoke({"texto": text})
        logger.info(
            "Validación OK — %d tecnologías, criticidad '%s'",
            len(resultado.tecnologias),
            resultado.nivel_de_criticidad.value,
        )
        return resultado
    except Exception as e:
        logger.error("Falló la extracción tras los reintentos: %s", e)
        return None