import asyncio
import logging

logging.basicConfig(level=logging.INFO, format="%(relativeCreated)6.0f ms | %(message)s")
log = logging.getLogger(__name__)

async def gpt_4_call( sem: asyncio.Semaphore) -> dict:
    async with sem:                              
        try:
                log.info("%s INICIA", 'GPT')
                await asyncio.sleep(0.5)
                log.info("%s TERMINA", 'GPT')     
                return {"modelo": 'GPT', "ok": True}
        except TimeoutError:
            return {"modelo": 'GPT', "ok": False, "error": "timeout"}

async def claude_3_call(sem: asyncio.Semaphore) -> dict:
    async with sem:                           
        try:
                log.info("%s INICIA", 'Claude')
                await asyncio.sleep(0.8)  
                log.info("%s TERMINA", 'Claude')
                return {"modelo": 'Claude', "ok": True}
        except TimeoutError:
            return {"modelo": 'Claude', "ok": False, "error": "timeout"}

async def local_llama_call(sem: asyncio.Semaphore) -> dict:
    async with sem:                            
        try:
                log.info("%s INICIA", 'Llama')
                await asyncio.sleep(3.0)
                log.info("%s TERMINA", 'Llama')
                return {"modelo": 'Llama', "ok": True}
        except TimeoutError:
            return {"modelo": 'Llama', "ok": False, "error": "timeout"}


# Funcion Principal para orquestar las llamadas a los modelos
async def call_models(total: int = 10) -> list[dict]:
    sem = asyncio.Semaphore(2)
    modelos = [gpt_4_call, claude_3_call, local_llama_call]
    tareas = []
    for i in range(total):
        modelo = modelos[i % len(modelos)]
        tareas.append(asyncio.create_task(modelo(sem), name=f"{modelo.__name__}#{i + 1}"))

    try:
        async with asyncio.timeout(2.0):
            await asyncio.gather(*tareas)
    except TimeoutError:
        log.error("Timeout: se superaron los %.1f s", 2.0)

    return [
        {"modelo": t.get_name(), "ok": False, "error": "timeout"} if t.cancelled() else t.result()
        for t in tareas
    ]


async def main() -> None:
    for resultado in await call_models():
        print(resultado)

asyncio.run(main())