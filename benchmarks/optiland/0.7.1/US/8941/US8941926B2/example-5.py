"""Zoom lens, 13 elements, 3.93 to 45.19 mm, f/1.83 to 2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d22
    1: (0.9, 9.3, 24.52, 16.59, 2.79),
    2: (15.9, 2.1, 16.72, 12.91, 6.47),
    3: (30.77, 2.1, 1.85, 5.39, 13.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.000503, 7.4458e-06, -2.4157e-08, -1.9834e-10),
    9: (0.0, -0.00071705, 7.9844e-06, -4.396e-08, -7.9512e-10),
    14: (0.0, -9.56e-05, 2.3812e-08, 0.0, 0.0),
    15: (0.0, 6.97e-05, 0.0, 0.0, 0.0),
    23: (0.0, -0.00053536, 1.443e-05, 9.6017e-08, 0.0),
    24: (0.0, -3.187e-05, 1.0162e-05, 3.2608e-07, 0.0),
}  # fmt: skip


def rows(d5, d9, d12, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (57.71, 2.0, 1.84666),  # 1
        (34.286, 9.6, 1.48749),
        (583.367, 0.15, None),
        (34.952, 5.4, 1.72916),
        (119.01, d5, None),  # 5
        (-699.8, 1.1, 1.72916),
        (7.469, 4.03, None),
        (53.197, 1.1, 1.53368),
        (19.372, d9, None),
        (-16.251, 0.85, 1.618),  # 10
        (154.322, 2.2, 1.94595),
        (-34.424, d12, None),
        (INF, 0.7, None),
        (13.039, 3.2, 1.53368),
        (-19.646, 0.15, None),  # 15
        (66.047, 0.7, 1.84666),
        (17.232, d17, None),
        (20.705, 3.4, 1.713),
        (-33.033, 0.15, None),
        (16.182, 3.8, 1.59551),  # 20
        (-16.182, 0.7, 1.80518),
        (15.696, d22, None),
        (-79.083, 1.6, 1.53368),
        (-13.627, 2.7, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, 0.3, None),
        (INF, 0.7, 1.51633),
        (INF, 0.5, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8941926B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
