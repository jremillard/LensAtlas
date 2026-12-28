"""LensLibrary/prism_spect: one prism between two ideal lenses. Optiland 0.7.1.

The coordinate breaks are turned into global positions of the surfaces; the ideal lenses are
Optiland's paraxial surfaces.
"""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic
from optiland.rays import RealRays
from scipy.spatial.transform import Rotation

WAVES = (0.45, 0.55, 0.65)
OBJECT_Z = -100.0
STOP_RADIUS = 10.0
SF66 = Material("SF66", "schott")

origin, axes = np.zeros(3), np.eye(3)


def tilt(tilt_x):
    """Coordinate break without decenter: turn about x."""
    global axes
    axes = axes @ Rotation.from_euler("X", tilt_x, degrees=True).as_matrix()


def surface(**extra):
    """Add a surface in the current frame."""
    rx, ry, rz = Rotation.from_matrix(axes).as_euler("xyz")
    lens.surfaces.add(
        index=len(lens.surfaces), x=origin[0], y=origin[1], z=origin[2], rx=rx, ry=ry, rz=rz,
        **extra,
    )  # fmt: skip


def move(thickness):
    """Go along the current z axis."""
    global origin
    origin = origin + thickness * axes[:, 2]


lens = Optic("LensLibrary/prism_spect")
lens.surfaces.add(index=0, z=OBJECT_Z)
surface(surface_type="paraxial", f=100.0, is_stop=True)  # 1
move(10)
tilt(16)  # 2
surface(material=SF66)  # 3, front of the prism
move(10)
tilt(-32)  # 4
surface(material="air")  # 5, back of the prism
tilt(51.22889874)  # 6
move(15)
surface(surface_type="paraxial", f=100.0)  # 7
move(100)
surface()  # 8, image

# rays from the object point to the top and bottom edge of the stop
y = np.array([STOP_RADIUS, -STOP_RADIUS])
x = np.zeros_like(y)
direction = np.c_[x, y, np.full_like(y, -OBJECT_Z)]
direction /= np.linalg.norm(direction, axis=1)[:, None]

largest = 0.0
for wave in WAVES:
    zero, one = np.zeros_like(y), np.ones_like(y)
    rays = RealRays(zero, zero, OBJECT_Z * one, *direction.T, one, wave * one)
    lens.surfaces.trace(rays)
    lens.surfaces[-1].geometry.localize(rays)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_ih": float(largest)}))
