from typing import Generator

from transformers import AutoTokenizer

from llm_engineering.settings import settings

def batch(list_: list, size: int) -> Generator[list, None, None]:
    yield from(list_[i: i + size] for i in range(0, len(list_), size))