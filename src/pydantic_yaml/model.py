from typing import Any

from pydantic import BaseModel, SecretBytes, model_validator

from .mixin import YamlModelMixin

_pre_doc = """`pydantic.BaseModel` class with built-in YAML support.

You can alternatively inherit from this to implement your model:
`(pydantic_yaml.YamlModelMixin, pydantic.BaseModel)`

See Also
--------
pydantic-yaml: https://github.com/NowanIlfideme/pydantic-yaml
pydantic: https://pydantic-docs.helpmanual.io/
pyyaml: https://pyyaml.org/
ruamel.yaml: https://yaml.readthedocs.io/en/latest/index.html
"""


class YamlModel(YamlModelMixin, BaseModel):
    __doc__ = _pre_doc + BaseModel.__doc__

    @model_validator(mode="before")
    @classmethod
    def _coerce_str_to_secret_bytes(cls, data: Any) -> Any:
        """Pydantic v2 is strict about `SecretBytes`; accept `str` like v1 did."""
        if not isinstance(data, dict):
            return data
        data = dict(data)
        for name, field in cls.model_fields.items():
            for key in (name, field.alias):
                if key is not None and field.annotation is SecretBytes and isinstance(data.get(key), str):
                    data[key] = data[key].encode()
        return data
