"""Zoom lens, 5 elements, 7.51 to 21.62 mm, f/3.7 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9
    1: (16.35, 8.37),
    2: (5.91, 11.76),
    3: (1.0, 16.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000620263, 8.15585e-05, -2.45369e-06, 2.5075e-08),
    2: (0.0, 0.000300523, 2.75079e-05, -9.01268e-07, 0.0),
    3: (0.0, -0.000950787, 0.000134775, -4.43015e-06, 5.17908e-08),
    5: (-7.363, 0.00376149, -6.88591e-05, -2.20188e-05, 2.9473e-06),
    8: (-100.0, 0.00318713, 0.000399294, -0.000102805, 1.15388e-05),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.68, 0.7, 1.755),  # 1
        (15.104, 1.0, 1.63494),
        (82.143, d3, None),
        (INF, -0.4, None),
        (6.141, 2.0, 1.8061),  # 5
        (-7.921, 0.7, 1.84666),
        (22.631, 2.1, 1.497),
        (22.47, 0.74, None),
        (INF, d9, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.42, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630146B2/example-4")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[7:-1])
print(json.dumps(out))
