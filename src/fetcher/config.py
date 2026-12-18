from dataclasses import dataclass


@dataclass(frozen=True)
class FetchConfig:
    timeout: float = 10.0
    max_concurrency: int = 5
    max_retries: int = 3