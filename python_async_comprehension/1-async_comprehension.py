#!/usr/bin/env python3
"""Defines async_comprehension, which collects values from a generator."""
from typing import List

async_generator = __import__('0-async_generator').async_generator


async def async_comprehension() -> List[float]:
    """Collect the 10 random numbers yielded by async_generator."""
    return [number async for number in async_generator()]
