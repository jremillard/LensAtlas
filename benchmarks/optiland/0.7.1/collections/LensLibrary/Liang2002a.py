"""LensLibrary/Liang2002a: eight-element objective for a confocal microendoscope. Optiland 0.7.1.

There is one wavelength, so every glass has the constant index listed in lens.md.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 1.064
HEIGHTS = (0.0, 0.25, 0.5)
STOP_RADIUS = 1.8

OBJECT = IdealMaterial(n=1.473542)
BK7 = IdealMaterial(n=1.5066348)
SF10 = IdealMaterial(n=1.7021716)
LAK10 = IdealMaterial(n=1.7031108)
WATER = IdealMaterial(n=1.3262178)

ROWS = [  # radius, thickness, material
    (INF, 2.015, BK7),
    (-3.616, 0.097, "air"),
    (-17.86, 2.143, SF10),
    (-5.997, 0.257, "air"),
    (5.666, 1.318, SF10),
    (INF, 0.52, "air"),
    (-3.181, 2.31, SF10),
    (11.521, 0.597, "air"),
    (-4.158, 1.011, SF10),  # stop
    (-3.242, 0.437, "air"),
    (INF, 1.0, SF10),
    (-7.331, 0.05, "air"),
    (3.2, 0.85, SF10),
    (7.614, 0.05, "air"),
    (1.436, 1.661, LAK10),
    (1.664, 0.45, WATER),
]

lens = Optic("LensLibrary/Liang2002a")
lens.surfaces.add(index=0, thickness=5.63, material=OBJECT)
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 9
    )
lens.surfaces.add(index=len(ROWS) + 1, radius=-1.994, material=WATER)  # curved image, in water
lens.set_aperture("float_by_stop_size", 2 * STOP_RADIUS)
lens.fields.set_type("object_height")
for height in HEIGHTS:
    lens.fields.add(y=height)
lens.wavelengths.add(WAVE, is_primary=True)


def value(x):
    return float(np.ravel(x)[0])


_, u = lens.paraxial.marginal_ray()
magnification = value(OBJECT.n(WAVE)) * value(u[0]) / (value(WATER.n(WAVE)) * value(u[-2]))

lens.ray_tracer.set_aiming("robust")
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for height in HEIGHTS:
    rays = lens.trace_generic(0, height / HEIGHTS[-1], px, py, WAVE)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({"zemax_mag": abs(magnification), "zemax_ih": float(largest)}))
