"""LensLibrary/czt_spect: Czerny-Turner spectrometer. Optiland 0.7.1.

The coordinate breaks are turned into global positions of the surfaces.
"""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.physical_apertures import OffsetRadialAperture
from optiland.rays import RealRays
from scipy.spatial.transform import Rotation

INF = np.inf
WAVES = (0.45, 0.55, 0.65)
NA = 0.05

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


lens = Optic("LensLibrary/czt_spect")
lens.surfaces.add(index=0, z=0.0)
advance(181.361149)
coordinate_break(60)
lens.surfaces.add(  # 3: collimator
    index=1, radius=-400.0, material="mirror",
    aperture=OffsetRadialAperture(25.0, offset_y=-60.0), **place(),
)  # fmt: skip
coordinate_break(-60)
advance(-166.361149)
coordinate_break(50.26320621, -10)
lens.surfaces.add(  # 6: grating, 600 lines/mm
    index=2, surface_type="grating", radius=INF, grating_order=-1, grating_period=1000 / 600,
    groove_orientation_angle=0.0, interaction_type="diffractive", material="mirror",
    is_stop=True, **place(),
)  # fmt: skip
coordinate_break(0, 10)
advance(166.361149)
coordinate_break(51.97568582)
coordinate_break(-60)
lens.surfaces.add(  # 10: re-imager
    index=3, radius=-400.0, material="mirror",
    aperture=OffsetRadialAperture(25.0, offset_y=60.0), **place(),
)  # fmt: skip
coordinate_break(58.61257294)
advance(-219.2420801)
lens.surfaces.add(index=4, **place())  # 12: detector

# cone of half angle asin(NA) about the z axis
slope = math.tan(math.asin(NA)) * np.array([1.0, -1.0])  # top and bottom edge rays
n = 1 / np.sqrt(1 + slope**2)
zero, one = np.zeros(2), np.ones(2)

largest = 0.0
for w in WAVES:
    rays = RealRays(zero, zero, zero, zero, slope * n, n, one, w * one)
    lens.surfaces.trace(rays)
    lens.surfaces[-1].geometry.localize(rays)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_ih": float(largest)}))
