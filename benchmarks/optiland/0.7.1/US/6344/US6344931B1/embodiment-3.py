"""Zoom lens, 8 elements, 8.5 to 32.5 mm, f/2.8 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d8, d16, d18
    1: (2.0, 28.07, 8.72, 0.013081),
    2: (11.37, 12.29, 15.13, 0.01972),
    3: (5.67, 1.7, 31.43, 0.019287),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0001048, -5.448e-07, -3.194e-09),
    15: (0.0, 5.578e-05, 1.303e-06, 5.122e-08),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (58.024, 3.34, 1.48749),  # 1
        (INF, d2, None),
        (21.621, 1.2, 1.804),
        (8.642, 4.6, None),
        (-37.411, 1.2, 1.7865),  # 5
        (26.915, 1.51, None),
        (19.048, 2.35, 1.84666),
        (77.188, d8, None),
        (INF, 1.0, None),
        (12.432, 2.71, 1.48749),  # 10
        (-57.067, 0.12, None),
        (11.653, 3.42, 1.48749),
        (16.341, 1.0, 1.84666),
        (8.204, 1.13, None),
        (47.025, 2.09, 1.58913),  # 15
        (-20.415, d16, None),
        (INF, 15.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344931B1/embodiment-3")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
