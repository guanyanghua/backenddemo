import asyncio
from contextlib import suppress

_task: asyncio.Task | None = None


async def heartbeat_task() -> None:
    while True:
        print("[task] backend heartbeat")
        await asyncio.sleep(60)


def start_scheduler() -> None:
    global _task
    if _task is None or _task.done():
        _task = asyncio.create_task(heartbeat_task())


def stop_scheduler() -> None:
    if _task is None:
        return

    _task.cancel()
    with suppress(asyncio.CancelledError):
        # The event loop will finish cancellation during shutdown.
        pass
