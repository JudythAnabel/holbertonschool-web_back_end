#!/usr/bin/env python3
"""Defines wait_random, a coroutine that waits a random delay."""
import asyncio
import random


async def wait_random(max_delay: int = 10) -> float:
    """Wait a random number of seconds up to max_delay and return it."""
    delay = random.uniform(0, max_delay)
    await asyncio.sleep(delay)
    return delay
