"""LensLibrary/dblamici_prism_spect1: double Amici prism between two ideal lenses. Optiland 0.7.1.

The coordinate breaks are turned into global positions of the surfaces; the ideal lenses are
Optiland's paraxial surfaces.
"""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic
from optiland.physical_apertures import RectangularAperture
from optiland.rays import RealRays
from scipy.spatial.transform import Rotation

WAVES = (0.45, 0.55, 0.65)
OBJECT_Z = -100.0
LAK22 = Material("N-LAK22", "schott")
SF66 = Material("SF66", "schott")

origin, axes = np.zeros(3), np.eye(3)


def coordinate_break(dy, tilt_x):
    """Decenter first, then turn about x."""
    global origin, axes
    origin = origin + axes @ [0.0, dy, 0.0]
    axes = axes @ Rotation.from_euler("X", tilt_x, degrees=True).as_matrix()


def surface(thickness, half_width=None, **extra):
    """Add a surface in the current frame, then move on by its thickness."""
    global origin
    rx, ry, rz = Rotation.from_matrix(axes).as_euler("xyz")
    if half_width:
        extra["aperture"] = RectangularAperture(-half_width, half_width, -half_width, half_width)
    lens.surfaces.add(
        index=len(lens.surfaces), x=origin[0], y=origin[1], z=origin[2], rx=rx, ry=ry, rz=rz,
        **extra,
    )  # fmt: skip
    origin = origin + thickness * axes[:, 2]


lens = Optic("LensLibrary/dblamici_prism_spect1")
lens.surfaces.add(index=0, z=OBJECT_Z)
surface(10, surface_type="paraxial", f=100.0, is_stop=True)  # 1
coordinate_break(0, 16)
surface(15, 14, material=LAK22)  # 3
coordinate_break(0, -16)
coordinate_break(2.516014866, -32.56306486)
surface(18, 16.41078157, material=SF66)  # 6
coordinate_break(-11.4951377, 65.12612972)
surface(12, 16.4, material=LAK22)  # 8
coordinate_break(9.706243378, -32.56306486)
coordinate_break(0, -16)
surface(15, 14, material="air")  # 11
coordinate_break(-4.301180787, 16)
surface(100, surface_type="paraxial", f=100.0)  # 13
surface(0)  # image

# rays from the object point that fill the stop of radius 10
radius, turn = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 2 * np.pi, 181))
x, y = 10 * (radius * np.cos(turn)).ravel(), 10 * (radius * np.sin(turn)).ravel()
direction = np.c_[x, y, np.full_like(x, -OBJECT_Z)]
direction /= np.linalg.norm(direction, axis=1)[:, None]

largest = 0.0
for w in WAVES:
    zero, one = np.zeros_like(x), np.ones_like(x)
    rays = RealRays(zero, zero, OBJECT_Z * one, *direction.T, one, w * one)
    lens.surfaces.trace(rays)
    lens.surfaces[-1].geometry.localize(rays)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_ih": float(largest)}))
