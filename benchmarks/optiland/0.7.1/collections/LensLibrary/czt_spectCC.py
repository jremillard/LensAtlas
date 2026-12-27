"""LensLibrary/czt_spectCC: Czerny-Turner spectrometer with a cylindrical lens. Optiland 0.7.1.

The coordinate breaks are turned into global positions of the surfaces.
"""

import json
import math

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic
from optiland.physical_apertures import OffsetRadialAperture, RectangularAperture
from optiland.rays import RealRays
from scipy.spatial.transform import Rotation

INF = np.inf
WAVES = (0.45, 0.55, 0.65)
NA = 0.05

origin, axes = np.zeros(3), np.eye(3)


def coordinate_break(dx, dy, tilt_x=0.0):
    """Decenter first, then turn about x."""
    global origin, axes
    origin = origin + axes @ [dx, dy, 0.0]
    axes = axes @ Rotation.from_euler("X", tilt_x, degrees=True).as_matrix()


def advance(thickness):
    global origin
    origin = origin + thickness * axes[:, 2]


def place():
    rx, ry, rz = Rotation.from_matrix(axes).as_euler("xyz")
    return {"x": origin[0], "y": origin[1], "z": origin[2], "rx": rx, "ry": ry, "rz": rz}


lens = Optic("LensLibrary/czt_spectCC")
lens.surfaces.add(index=0, z=0.0)
advance(181.161)
coordinate_break(0, 60)
lens.surfaces.add(  # 3: collimator
    index=1, radius=-400.0, material="mirror",
    aperture=OffsetRadialAperture(25.0, offset_y=-60.0), **place(),
)  # fmt: skip
coordinate_break(0, -60)
advance(-166.161)
coordinate_break(0, 50.20104353, -10)
lens.surfaces.add(  # 6: grating, 600 lines/mm
    index=2, surface_type="grating", radius=INF, grating_order=-1, grating_period=1000 / 600,
    groove_orientation_angle=0.0, interaction_type="diffractive", material="mirror",
    aperture=OffsetRadialAperture(25.0), is_stop=True, **place(),
)  # fmt: skip
coordinate_break(0, 0, 10)
advance(166.161)
coordinate_break(0, 51.91315389)
coordinate_break(0, -60)
lens.surfaces.add(  # 10: re-imager
    index=3, radius=-400.0, material="mirror",
    aperture=OffsetRadialAperture(25.0, offset_y=60.0), **place(),
)  # fmt: skip
coordinate_break(0, 58.61257294)
advance(-147.6397896)
lens.surfaces.add(  # 12: plane face of the cylindrical lens
    index=4, material=Material("N-BK7", "schott"),
    aperture=RectangularAperture(-25, 25, -20, 20), **place(),
)  # fmt: skip
advance(-3.54)
lens.surfaces.add(  # 13: cylinder, curved in YZ
    index=5, surface_type="toroidal", radius=-206.72, radius_y=-206.72, radius_x=INF,
    toroidal_coeffs_poly_y=[], material="air",
    aperture=RectangularAperture(-25, 25, -20, 20), **place(),
)  # fmt: skip
advance(-83.7239501)  # surface 14 is a plane in air at the vertex of surface 13
lens.surfaces.add(index=6, **place())

# cone of half angle asin(NA) about the z axis, filled evenly in the tangent
radius, turn = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 2 * np.pi, 181))
slope = math.tan(math.asin(NA))
u, v = slope * (radius * np.cos(turn)).ravel(), slope * (radius * np.sin(turn)).ravel()
n = 1 / np.sqrt(1 + u**2 + v**2)

largest = 0.0
for w in WAVES:
    zero, one = np.zeros_like(u), np.ones_like(u)
    rays = RealRays(zero, zero, zero, u * n, v * n, n, one, w * one)
    lens.surfaces.trace(rays)
    lens.surfaces[-1].geometry.localize(rays)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_ih": float(largest)}))
