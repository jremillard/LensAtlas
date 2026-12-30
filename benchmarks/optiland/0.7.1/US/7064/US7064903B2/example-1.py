"""Zoom lens, 18 elements, 1 to 12.6 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d17, d36
    1: (0.07, 4.95, 0.22, 0.636786),
    2: (3.17, 1.41, 0.65, 0.651125),
    3: (4.92, 0.16, 0.15, 0.635219),
}


def rows(d7, d14, d17, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (56.805, 0.24, 1.81265),  # 1
        (9.4, 1.22, 1.48915),
        (-46.355, 0.69, None),
        (11.809, 0.94, 1.62287),
        (-38.196, 0.02, None),  # 5
        (5.792, 0.71, 1.65425),
        (13.718, d7, None),
        (12.305, 0.11, 1.88814),
        (2.16, 0.36, None),
        (12.728, 0.09, 1.80811),  # 10
        (4.616, 0.49, None),
        (-2.008, 0.09, 1.77621),
        (5.476, 0.34, 1.93306),
        (-5.07, d14, None),
        (-2.817, 0.1, 1.77621),  # 15
        (3.149, 0.4, 1.81265),
        (-84.53, d17, None),
        (INF, 0.24, None),
        (-32.761, 0.49, 1.60891),
        (-2.554, 0.02, None),  # 20
        (5.672, 0.7, 1.48915),
        (-2.343, 0.13, 1.88815),
        (27.414, 0.03, None),
        (4.319, 0.44, 1.51976),
        (-11.904, 4.02, None),  # 25
        (9.103, 0.11, 1.85482),
        (3.78, 0.23, None),
        (12.185, 0.39, 1.49845),
        (-4.945, 0.02, None),
        (2.936, 0.79, 1.48915),  # 30
        (117.484, 0.18, None),
        (-16.089, 0.26, 1.48915),
        (-9.986, 0.54, None),
        (INF, 3.23, 1.60718),
        (INF, 1.74, 1.51825),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7064903B2/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
