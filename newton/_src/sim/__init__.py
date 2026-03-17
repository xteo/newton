# SPDX-FileCopyrightText: Copyright (c) 2025 The Newton Developers
# SPDX-License-Identifier: Apache-2.0
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from .articulation import eval_fk, eval_ik, eval_jacobian, eval_mass_matrix
from .builder import ModelBuilder
from .contacts import Contacts
from .control import Control
from .enums import (
    BodyFlags,
    EqType,
    JointTargetMode,
    JointType,
)
from .model import Model
from .state import State

# CollisionPipeline is lazy-loaded: its module (collide.py) transitively imports
# heavy geometry modules (narrow_phase → contact_reduction_global ~140ms,
# sdf_texture ~27ms, etc.) that are only needed when collision detection runs.
_LAZY_SIM_ATTRS = {"CollisionPipeline": (".collide", "CollisionPipeline")}


def __getattr__(name: str):  # noqa: N807
    if name in _LAZY_SIM_ATTRS:
        import importlib  # noqa: PLC0415

        module_path, attr_name = _LAZY_SIM_ATTRS[name]
        module = importlib.import_module(module_path, __name__)
        value = getattr(module, attr_name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "BodyFlags",
    "CollisionPipeline",
    "Contacts",
    "Control",
    "EqType",
    "JointTargetMode",
    "JointType",
    "Model",
    "ModelBuilder",
    "State",
    "eval_fk",
    "eval_ik",
    "eval_jacobian",
    "eval_mass_matrix",
]
