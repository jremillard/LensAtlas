"""Projection lens, 15 elements, 42.4 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (110.415, 2.4, 1.62299),  # 1
    (37.258, 8.758, None),
    (-1641.382, 4.473, 1.7433),
    (-73.872, 7.966, None),
    (INF, 2.477, 1.58913),  # 5
    (34.291, 11.282, None),
    (-29.398, 2.229, 1.62299),
    (-82.521, 2.166, None),
    (-993.445, 2.0, 1.62004),
    (55.505, 0.01, None),  # 10
    (55.505, 8.85, 1.6968),
    (-46.766, 1.025, None),
    (87.52, 4.618, 1.58913),
    (-160.176, 37.379, None),
    (INF, 4.399, None),  # 15
    (-104.346, 1.8, 1.58913),
    (40.945, 5.185, None),
    (51.217, 6.044, 1.7552),
    (-3122.804, 6.41, None),
    (-191.868, 2.0, 1.6727),  # 20
    (57.653, 7.147, None),
    (70.038, 7.292, 1.497),
    (-70.038, 7.403, None),
    (72.603, 8.317, 1.45847),
    (-72.603, 3.021, None),  # 25
    (-85.577, 2.2, 1.8061),
    (57.083, 4.531, None),
    (115.818, 6.961, 1.497),
    (-68.794, 0.3, None),
    (60.065, 7.254, 1.497),  # 30
    (-173.902, 9.625, None),
    (INF, 70.0, 1.5168),
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 2.8463, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
