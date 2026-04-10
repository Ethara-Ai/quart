from __future__ import annotations

import json
from typing import Any
from typing import IO
from typing import TYPE_CHECKING

from flask.json.provider import _default

from ..globals import current_app

if TYPE_CHECKING:
    from ..wrappers import Response  # noqa: F401


def dumps(object_: Any, **kwargs: Any) -> str:
    pass


def dump(object_: Any, fp: IO[str], **kwargs: Any) -> None:
    pass


def loads(object_: str | bytes, **kwargs: Any) -> Any:
    if current_app:
        return current_app.json.loads(object_, **kwargs)
    else:
        return json.loads(object_, **kwargs)


def load(fp: IO[str], **kwargs: Any) -> Any:
    pass


def jsonify(*args: Any, **kwargs: Any) -> Response:
    return current_app.json.response(*args, **kwargs)  # type: ignore
