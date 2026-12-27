"""LensLibrary/echelle_spect_prism: echelle spectrometer with a cross-dispersing prism. Optiland 0.7.1.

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
SF66 = Material("SF66", "schott")

origin, axes = np.zeros(3), np.eye(3)


def coordinate_break(dx=0.0, tilt_x=0.0, tilt_y=0.0):
    """Decenter first, then turn about x, then about the new y."""
    global origin, axes
    origin = origin + axes @ [dx, 0.0, 0.0]
    axes = axes @ Rotation.from_euler("XYZ", [tilt_x, tilt_y, 0], degrees=True).as_matrix()


def surface(thickness, **extra):
    """Add a surface in the current frame, then move on by its thickness."""
    global origin
    rx, ry, rz = Rotation.from_matrix(axes).as_euler("xyz")
    lens.surfaces.add(
        index=len(lens.surfaces), x=origin[0], y=origin[1], z=origin[2], rx=rx, ry=ry, rz=rz,
        **extra,
    )  # fmt: skip
    origin = origin + thickness * axes[:, 2]


lens = Optic("LensLibrary/echelle_spect_prism")
lens.surfaces.add(index=0, z=-10.0)
surface(25)  # 1
surface(100, surface_type="paraxial", f=100.0)  # 2
surface(200)  # 3: slit
surface(10, surface_type="paraxial", f=200.0, is_stop=True)  # 4
coordinate_break(tilt_y=19)
surface(10, material=SF66)  # 6
coordinate_break(tilt_y=-38)
surface(0, material="air")  # 8
coordinate_break(tilt_y=66.34617868)
surface(200)  # 10
coordinate_break(tilt_x=40)
surface(  # 12: echelle, 31.6 lines/mm
    0, surface_type="grating", radius=np.inf, grating_order=-54, grating_period=1000 / 31.6,
    groove_orientation_angle=0.0, interaction_type="diffractive", material="mirror",
)  # fmt: skip
coordinate_break(dx=-0.7678086334, tilt_x=-18.24689807)
origin = origin - 150 * axes[:, 2]
surface(-150, surface_type="paraxial", f=150.0)  # 14
surface(0)  # 15: image

# collimated beam of 10 mm diameter on axis
radius, turn = np.meshgrid(np.linspace(0, 5, 41), np.linspace(0, 2 * np.pi, 181))
x, y = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()

largest = 0.0
for w in WAVES:
    zero, one = np.zeros_like(x), np.ones_like(x)
    rays = RealRays(x, y, -10 * one, zero, zero, one, one, w * one)
    lens.surfaces.trace(rays)
    lens.surfaces[-1].geometry.localize(rays)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_h": float(largest)}))
