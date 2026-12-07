#!/usr/bin/env python3
"""Defines task_wait_n, which runs task_wait_random n times concurrently."""
import asyncio
from typing import List

task_wait_random = __import__('3-tasks').task_wait_random


async def task_wait_n(n: int, max_delay: int) -> List[float]:
    """Run task_wait_random n times and return delays as they finish."""
    delays = []
    for finished in asyncio.as_completed(
            [task_wait_random(max_delay) for _ in range(n)]):
        delays.append(await finished)
    return delays
