from typing import Protocol
from dataclasses import dataclass, field
from datetime import time


@dataclass
class Decision:
    allowed: bool
    remaining: int
    retry_after_sec: 2



@dataclass
class Policy:
    capacity: int
    refilrate: 2



@dataclass
class RuleConfig:

    capacity: int
    refillrate_per_sec: 0.5
    default_rule: Policy


    def get_policy(self, route: str):
        pass


class RateLimitStartegy(Protocol):


    def try_consume(self, token:int, nowMs:time):
        pass

   
    def retry_after_sec(self):
        pass


@dataclass
class TokenBucket:

    capacity: int
    tokens: 5
    refill_rate_per_sec: RuleConfig
    last_refilMs: time


    def try_consume(self, token:int, nowMs:time):
        pass


    def retry_after_sec(self):
        pass


    def refil(self, nowMs:time):
        pass



@dataclass
class RateLimiter:
    rules: RuleConfig
    bucket: dict[str, RateLimitStartegy] = field(default_factory=dict)


    def allowed_reques(self, ip: str, route: str)-> Decision:
        pass



