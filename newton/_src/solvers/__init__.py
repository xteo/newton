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

from .flags import SolverNotifyFlags
from .solver import SolverBase

_LAZY_IMPORTS = {
    "SolverFeatherstone": (".featherstone", "SolverFeatherstone"),
    "SolverImplicitMPM": (".implicit_mpm", "SolverImplicitMPM"),
    "SolverKamino": (".kamino", "SolverKamino"),
    "SolverMuJoCo": (".mujoco", "SolverMuJoCo"),
    "SolverSemiImplicit": (".semi_implicit", "SolverSemiImplicit"),
    "SolverStyle3D": (".style3d.solver_style3d", "SolverStyle3D"),
    "SolverVBD": (".vbd", "SolverVBD"),
    "SolverXPBD": (".xpbd", "SolverXPBD"),
    "style3d": (".style3d", None),
}


def __getattr__(name):
    if name in _LAZY_IMPORTS:
        module_path, attr_name = _LAZY_IMPORTS[name]
        import importlib

        module = importlib.import_module(module_path, __package__)
        if attr_name is not None:
            obj = getattr(module, attr_name)
        else:
            obj = module
        globals()[name] = obj
        return obj
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "SolverBase",
    "SolverFeatherstone",
    "SolverImplicitMPM",
    "SolverKamino",
    "SolverMuJoCo",
    "SolverNotifyFlags",
    "SolverSemiImplicit",
    "SolverStyle3D",
    "SolverVBD",
    "SolverXPBD",
]
