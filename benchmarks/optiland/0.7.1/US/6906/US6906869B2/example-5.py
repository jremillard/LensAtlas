"""Zoom lens, 8 elements, 29.007 to 101.535 mm, f/4.96 to 13. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (13.26, 6.485697),
    2: (5.7, 31.664372),
    3: (1.63, 79.122247),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.98676e-05, 2.77166e-07, -1.09047e-08, 8.59224e-11),
    10: (-11.373, 1.12656e-05, 8.2017e-08, 1.04489e-08, -4.67672e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-16.974, 2.0, 1.804),  # 1
        (11.536, 4.04, 1.70154),
        (-85.814, 0.2, None),
        (16.721, 1.5, 1.69895),
        (10.591, 3.65, 1.48749),  # 5
        (-171.561, 1.44, None),
        (24.827, 3.32, 1.58313),
        (-21.646, 1.0, None),
        (INF, d9, None),
        (-31.693, 1.9, 1.52542),  # 10
        (-34.642, 0.2, None),
        (-52.288, 2.2, 1.6398),
        (-26.183, 4.6, None),
        (-10.58, 1.6, 1.741),
        (-68.737, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906869B2/example-5")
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
