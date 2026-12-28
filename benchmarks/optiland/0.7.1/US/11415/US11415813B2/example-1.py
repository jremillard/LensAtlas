"""US11415813B2/example-1: camera lens, 16 elements, 80.45 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 80.45 / 2.9
HALF_FIELD = 15.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (266.663, 3.37, (1.92286, 18.9)),  # 1
    (-232.817, 0.29, None),
    (53.243, 3.94, (1.53775, 74.7)),
    (244.493, 2.26, None),
    (-206.031, 1.49, (1.8081, 22.8)),  # 5
    (38.707, 3.57, None),
    (113.993, 4.63, (1.6968, 56.5)),
    (-50.44, 1.49, (1.89286, 20.4)),
    (-79.587, 1.44, None),
    (35.848, 3.44, (1.72916, 54.7)),  # 10
    (237.265, 2.43, None),
    (-468.325, 1.18, (1.91082, 35.3)),
    (42.384, 2.3, None),
    (-133.981, 1.0, (1.883, 40.8)),
    (32.005, 3.56, (1.92286, 18.9)),  # 15
    (1478.063, 19.41, None),
    (INF, 1.5, None),  # 17: stop
    (153.365, 3.63, (1.788, 47.4)),
    (-50.098, 0.2, None),
    (60.117, 5.67, (1.67, 57.3)),  # 20
    (-23.966, 1.21, (1.80518, 25.4)),
    (-68.247, 1.62, None),
    (-52.772, 4.32, (2.00069, 25.5)),
    (-23.931, 1.1, (1.7, 48.1)),
    (61.92, 25.48, None),  # 25
    (-20.736, 1.5, (1.963, 24.1)),
    (1853.066, 0.61, None),
    (147.374, 7.32, (1.788, 47.4)),
    (-32.824, 13.72, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11415813B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
