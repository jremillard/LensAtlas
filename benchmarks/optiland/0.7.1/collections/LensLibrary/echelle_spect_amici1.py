"""LensLibrary/echelle_spect_amici1: echelle spectrometer with a double Amici prism. Optiland 0.7.1.

The coordinate breaks are turned into global positions of the surfaces; the ideal lenses are
Optiland's paraxial surfaces.
"""

import json

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic
from optiland.rays import RealRays
from scipy.spatial.transform import Rotation

WAVES = (0.45, 0.55, 0.65, 0.75, 0.85)
LAK22 = Material("N-LAK22", "schott")
SF66 = Material("SF66", "schott")

origin, axes = np.zeros(3), np.eye(3)


def coordinate_break(dx=0.0, dy=0.0, tilt_x=0.0, tilt_y=0.0):
    """Decenter first, then turn about x, then about the new y."""
    global origin, axes
    origin = origin + axes @ [dx, dy, 0.0]
    axes = axes @ Rotation.from_euler("XYZ", [tilt_x, tilt_y, 0], degrees=True).as_matrix()


def advance(thickness):
    global origin
    origin = origin + thickness * axes[:, 2]


def surface(thickness, **extra):
    """Add a surface in the current frame, then move on by its thickness."""
    rx, ry, rz = Rotation.from_matrix(axes).as_euler("xyz")
    lens.surfaces.add(
        index=len(lens.surfaces), x=origin[0], y=origin[1], z=origin[2], rx=rx, ry=ry, rz=rz,
        **extra,
    )  # fmt: skip
    advance(thickness)


lens = Optic("LensLibrary/echelle_spect_amici1")
lens.surfaces.add(index=0, z=-10.0)
surface(25)  # 1
surface(100, surface_type="paraxial", f=100.0)  # 2
surface(200)  # 3: slit
surface(10, surface_type="paraxial", f=200.0, is_stop=True)  # 4
coordinate_break(tilt_y=22)
surface(25, material=LAK22)  # 6
coordinate_break(tilt_y=-22)
coordinate_break(dx=-5.729768088, tilt_y=-48.475)
surface(25, material=SF66)  # 9
coordinate_break(dx=26.33833065, tilt_y=96.95)
surface(9, material=LAK22)  # 11
coordinate_break(dx=-17.94194584, tilt_y=-48.475)
coordinate_break(tilt_y=-22)
surface(15, material="air")  # 14
coordinate_break(dx=3.127079924, tilt_y=22)
advance(185)
coordinate_break(dx=-33.36708404, tilt_x=40)
surface(  # 17: echelle, 25 lines/mm
    0, surface_type="grating", radius=np.inf, grating_order=-55, grating_period=1000 / 25,
    groove_orientation_angle=0.0, interaction_type="diffractive", material="mirror",
)  # fmt: skip
coordinate_break(tilt_x=-18.24689807)
advance(-150)
coordinate_break(dx=-27.08806582, dy=7.486272039, tilt_x=2.857174584, tilt_y=10.22409681)
surface(-150, surface_type="paraxial", f=150.0)  # 20
surface(0)  # 21: image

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
