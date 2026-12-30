"""Zoom lens, 9 elements, 38 to 90 mm, f/4 to 7.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d17
    1: (4.693, 12.101, 9.034283),
    2: (10.344, 6.45, 23.2929),
    3: (14.688, 2.106, 44.62181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 7.072e-05, 5.5535e-07, -1.001e-08, -1.0004e-10),
    14: (0.0, -5.1377e-05, -1.1688e-07, 2.4779e-10, 0.0),
}  # fmt: skip


def rows(d3, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.5863, 1.0989, 1.72151),  # 1
        (11.5034, 2.9786, 1.51821),
        (30.2408, d3, None),
        (INF, 1.6588, None),
        (-10.5855, 1.0272, 1.8061),  # 5
        (-26.6139, 0.0997, None),
        (18.1864, 1.0776, 1.72825),
        (16.075, 0.5992, None),
        (49.7734, 2.418, 1.56384),
        (-11.7145, 0.1994, None),  # 10
        (-36.4049, 1.2383, 1.8061),
        (-22.0972, d12, None),
        (-18.7079, 2.3995, 1.50137),
        (-26.4644, 1.13, None),
        (-17.1323, 0.8497, 1.51821),  # 15
        (73.0838, 1.3998, 1.6727),
        (110.9606, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5148321A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
