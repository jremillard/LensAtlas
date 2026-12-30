"""Zoom lens, 7 elements, 39.001 to 120.958 mm, f/5.96 to 12.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (2.65, 12.97, 9.721142),
    2: (6.02, 7.43, 27.587048),
    3: (12.37, 1.85, 57.059528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.59412e-05, -1.83764e-05, 1.32295e-06, -6.73809e-08, 8.48598e-10),
    8: (0.0, 0.000104507, -2.26564e-05, 1.92669e-06, -1.01402e-07, 1.74362e-09),
    10: (0.0, 0.000173069, -6.89901e-07, 3.63145e-08, -2.12637e-09, 2.62176e-11),
    11: (0.0, 2.54833e-05, 1.97264e-06, -8.39671e-08, 5.62363e-10, 1.83578e-12),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (21.155, 3.43, 1.497),  # 1
        (-48.151, 1.0, 1.84666),
        (-101.27, d3, None),
        (-11.713, 1.0, 1.788),
        (8.716, 3.18, 1.54814),  # 5
        (-31.23, 0.27, None),
        (30.728, 2.99, 1.58313),
        (-9.846, 0.8, None),
        (INF, d9, None),
        (-28.558, 2.5, 1.58423),  # 10
        (-26.035, 4.32, None),
        (-8.738, 1.5, 1.741),
        (-26.93, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710935B2/example-5")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
