# Pipeline de extracción de entidades técnicas

Pre-entrega 2 - AI Engineering

Recibe un texto técnico sin procesar (una descripción de arquitectura, un log de
error) y devuelve un objeto validado con las tecnologías que menciona, el nivel
de criticidad y un resumen.

## Archivos

- `schemas.py` - el modelo Pydantic con la estructura de salida
- `chain.py` - la cadena LCEL y la función `process_text()`
- `test_pipeline.py` - script de prueba con dos casos

## Cómo correrlo

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Copiar `.env.example` a `.env` y poner la clave:

```
ANTHROPIC_API_KEY=tu_clave
```

Después:

```bash
python test_pipeline.py
```

## Salida

```json
{
  "tecnologias": ["FastAPI", "Redis", "PostgreSQL"],
  "nivel_de_criticidad": "alta",
  "resumen_tecnico": "Bajo carga concurrente, el pool de conexiones a PostgreSQL se satura en una API construida con FastAPI, provocando timeouts en los usuarios."
}
```

## Resiliencia

La cadena usa `.with_retry(stop_after_attempt=3)`. Si el modelo devuelve algo que
no cumple el esquema, reintenta hasta 3 veces antes de dar error. La función
`process_text()` captura la excepción y devuelve `None` en vez de cortar el
programa.

Los logs muestran cuándo entra un texto, cuándo la validación sale bien y cuándo
falla.

## Prueba de estrés

Además del caso normal probé con un texto ambiguo que no menciona ninguna
tecnología: "El sistema anda raro desde ayer, a veces tarda y a veces no."

El esquema exige que la lista de tecnologías tenga al menos un elemento
(`min_length=1`), así que el modelo no podía devolverla vacía. Lo que hizo fue
llenar el campo con `<UNKNOWN>` para cumplir la restricción.

La validación pasó, pero el dato no sirve. Si esto procesara muchos textos, esos
`<UNKNOWN>` se mezclarían con las tecnologías reales en cualquier conteo
posterior.

La conclusión es que un esquema que valida no garantiza datos útiles. Pydantic
verificó que la lista tuviera un elemento, no que ese elemento significara algo.
Cuando la restricción es más estricta que la realidad del texto, el modelo
completa el campo con lo que sea para poder responder.

Para un caso real convendría permitir la lista vacía y que el sistema pueda
decir que no encontró nada, en vez de forzar un valor.