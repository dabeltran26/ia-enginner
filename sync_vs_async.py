import asyncio
import time

async def llamar_llm(nombre, segundos):
    await asyncio.sleep(segundos)  # simula la espera de red de una API
    return f"{nombre} respondió"

async def main():
    inicio = time.perf_counter()
    for nombre in ("A", "B", "C"):  # secuencial: cada espera empieza cuando termina la anterior
        await llamar_llm(nombre, 2)
    print(f"Secuencial: {time.perf_counter() - inicio:.1f} s")

    inicio = time.perf_counter()  # concurrente: las tres esperas corren a la vez
    respuestas = await asyncio.gather(*(llamar_llm(n, 2) for n in ("A", "B", "C")))
    print(respuestas)
    print(f"Con gather: {time.perf_counter() - inicio:.1f} s")

asyncio.run(main())
