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

from .flags import ParticleFlags, ShapeFlags
from .inertia import compute_inertia_shape, compute_inertia_sphere, transform_inertia
from .sdf_utils import SDF
from .types import (
    Gaussian,
    GeoType,
    Heightfield,
    Mesh,
    TetMesh,
)
from .utils import compute_shape_radius

# Collision-related modules are deferred: collision_primitive (~39 ms),
# broad_phase_sap (~26 ms), broad_phase_nxn (~6 ms), broad_phase_common (~4 ms),
# and terrain_generator are only needed when collision detection or terrain
# generation actually runs, not at ``import newton`` time.
_LAZY_GEOMETRY_ATTRS = {
    "BroadPhaseAllPairs": ("broad_phase_nxn", "BroadPhaseAllPairs"),
    "BroadPhaseExplicit": ("broad_phase_nxn", "BroadPhaseExplicit"),
    "BroadPhaseSAP": ("broad_phase_sap", "BroadPhaseSAP"),
    "collide_box_box": ("collision_primitive", "collide_box_box"),
    "collide_capsule_box": ("collision_primitive", "collide_capsule_box"),
    "collide_capsule_capsule": ("collision_primitive", "collide_capsule_capsule"),
    "collide_plane_box": ("collision_primitive", "collide_plane_box"),
    "collide_plane_capsule": ("collision_primitive", "collide_plane_capsule"),
    "collide_plane_cylinder": ("collision_primitive", "collide_plane_cylinder"),
    "collide_plane_ellipsoid": ("collision_primitive", "collide_plane_ellipsoid"),
    "collide_plane_sphere": ("collision_primitive", "collide_plane_sphere"),
    "collide_sphere_box": ("collision_primitive", "collide_sphere_box"),
    "collide_sphere_capsule": ("collision_primitive", "collide_sphere_capsule"),
    "collide_sphere_cylinder": ("collision_primitive", "collide_sphere_cylinder"),
    "collide_sphere_sphere": ("collision_primitive", "collide_sphere_sphere"),
    "create_mesh_heightfield": ("terrain_generator", "create_mesh_heightfield"),
    "create_mesh_terrain": ("terrain_generator", "create_mesh_terrain"),
    "test_group_pair": ("broad_phase_common", "test_group_pair"),
    "test_world_and_group_pair": ("broad_phase_common", "test_world_and_group_pair"),
}


def __getattr__(name: str):  # noqa: N807
    if name in _LAZY_GEOMETRY_ATTRS:
        import importlib  # noqa: PLC0415

        module_name, attr_name = _LAZY_GEOMETRY_ATTRS[name]
        module = importlib.import_module(f".{module_name}", __name__)
        value = getattr(module, attr_name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "SDF",
    "BroadPhaseAllPairs",
    "BroadPhaseExplicit",
    "BroadPhaseSAP",
    "Gaussian",
    "GeoType",
    "Heightfield",
    "Mesh",
    "ParticleFlags",
    "ShapeFlags",
    "TetMesh",
    "collide_box_box",
    "collide_capsule_box",
    "collide_capsule_capsule",
    "collide_plane_box",
    "collide_plane_capsule",
    "collide_plane_cylinder",
    "collide_plane_ellipsoid",
    "collide_plane_sphere",
    "collide_sphere_box",
    "collide_sphere_capsule",
    "collide_sphere_cylinder",
    "collide_sphere_sphere",
    "compute_inertia_shape",
    "compute_inertia_sphere",
    "compute_shape_radius",
    "create_mesh_heightfield",
    "create_mesh_terrain",
    "test_group_pair",
    "test_world_and_group_pair",
    "transform_inertia",
]
