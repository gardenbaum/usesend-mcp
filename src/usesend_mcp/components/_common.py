"""Helpers shared by the tool components."""

import re
from typing import Any

from fastmcp import Context

_SNAKE_UNDERSCORE = re.compile(r"_([a-z0-9])")


def get_client(ctx: Context) -> Any:
    """Return the useSend client that the server lifespan opened."""
    return ctx.lifespan_context["usesend"]


def to_camel_case(name: str) -> str:
    """Convert a ``snake_case`` name to useSend's ``camelCase``."""
    return _SNAKE_UNDERSCORE.sub(lambda m: m.group(1).upper(), name)


def compact(**kwargs: Any) -> dict[str, Any]:
    """Build a JSON body or query params, dropping ``None`` values and camelCasing keys."""
    return {to_camel_case(key): value for key, value in kwargs.items() if value is not None}
