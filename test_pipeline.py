import asyncio

from chain import process_text

TEXTOS = [
    # Caso normal: texto técnico con tecnologías explícitas
    "La API está construida en FastAPI con caché en Redis y persistencia en "
    "PostgreSQL. Bajo carga concurrente el pool de conexiones se satura y el "
    "servicio empieza a devolver timeouts a los usuarios.",

    # Prueba de estrés: texto ambiguo, sin tecnologías claras
    "El sistema anda raro desde ayer, a veces tarda y a veces no.",
]


async def main():
    for texto in TEXTOS:
        print("\n" + "=" * 60)
        print("ENTRADA:", texto[:80], "...")
        resultado = await process_text(texto)
        if resultado:
            print(resultado.model_dump_json(indent=2))
        else:
            print("No se pudo extraer información validada.")


if __name__ == "__main__":
    asyncio.run(main())