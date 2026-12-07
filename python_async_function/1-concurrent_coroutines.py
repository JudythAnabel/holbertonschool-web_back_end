#!/usr/bin/env python3
"""Defines wait_n, which runs wait_random n times concurrently."""
import asyncio
from typing import List

wait_random = __import__('0-basic_async_syntax').wait_random


async def wait_n(n: int, max_delay: int) -> List[float]:
    """Run wait_random n times at once and return delays as they finish."""
    delays = []
    for finished in asyncio.as_completed(
            [wait_random(max_delay) for _ in range(n)]):
        delays.append(await finished)
    return delays
