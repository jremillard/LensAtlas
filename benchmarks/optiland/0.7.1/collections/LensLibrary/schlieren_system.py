"""LensLibrary/schlieren_system: schlieren imaging system with two concave mirrors. Optiland 0.7.1.

The coordinate breaks are turned into global positions of the surfaces.
"""

import json

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture
from optiland.rays import RealRays
from scipy.spatial.transform import Rotation

WAVES = (0.45, 0.55, 0.65)
OBJECT_Z = -1524.0
STOP = 152.0

origin, axes = np.zeros(3), np.eye(3)


def coordinate_break(dy, tilt_x=0.0):
    """Decenter first, then turn about x."""
    global origin, axes
    origin = origin + axes @ [0.0, dy, 0.0]
    axes = axes @ Rotation.from_euler("X", tilt_x, degrees=True).as_matrix()


def advance(thickness):
    global origin
    origin = origin + thickness * axes[:, 2]


def place():
    rx, ry, rz = Rotation.from_matrix(axes).as_euler("xyz")
    return {"x": origin[0], "y": origin[1], "z": origin[2], "rx": rx, "ry": ry, "rz": rz}


lens = Optic("LensLibrary/schlieren_system")
lens.surfaces.add(index=0, z=OBJECT_Z)
coordinate_break(0, -4.5)
first = (origin, axes)
lens.surfaces.add(
    index=1, radius=-3048.0, material="mirror", is_stop=True,
    aperture=RadialAperture(STOP + 1e-6), **place(),
)  # fmt: skip
advance(-1524)
coordinate_break(-119.9414012)
lens.surfaces.add(index=2, **place())  # 4: plane in air
advance(-1524)
coordinate_break(-119.9414012)
lens.surfaces.add(index=3, radius=3048.0, material="mirror", **place())
advance(1524)
coordinate_break(-119.9414012, 4.5)
lens.surfaces.add(index=4, **place())

# rays from the object point to points that fill the stop on the first mirror
radius, turn = np.meshgrid(np.linspace(0, STOP, 41), np.linspace(0, 2 * np.pi, 181))
x, y = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
sag = np.ravel(lens.surfaces[1].geometry.sag(x, y))
points = first[0] + np.c_[x, y, sag] @ first[1].T
direction = points - [0.0, 0.0, OBJECT_Z]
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
