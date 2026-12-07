#!/usr/bin/env python3
"""Defines async_generator, which yields 10 random numbers asynchronously."""
import asyncio
import random
from typing import AsyncGenerator


async def async_generator() -> AsyncGenerator[float, None]:
    """Wait 1 second, then yield a random number from 0 to 10, ten times."""
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
