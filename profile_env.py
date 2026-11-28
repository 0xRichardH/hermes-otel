try:
    from agent.secret_scope import get_secret_str as getenv
except ModuleNotFoundError as exc:
    if exc.name not in {"agent", "agent.secret_scope"}:
        raise
    from os import getenv

__all__ = ["getenv"]
