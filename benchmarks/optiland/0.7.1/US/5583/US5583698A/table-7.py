"""Zoom lens, 10 elements, 4 to 39.751 mm, f/1.841 to 2.248. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d20
    1: (0.7, 13.549, 4.742, 1.008, 2.025536),
    2: (9.346, 4.903, 1.661, 4.089, 2.033212),
    3: (11.771, 2.478, 4.007, 1.743, 2.03189),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.273356, -6.83552e-05, -3.04075e-05, -1.14272e-07, 1.71387e-08),
    12: (0.0, 0.000211932, -3.5612e-05, 2.39333e-07, 3.2246e-09),
    15: (-2.60011, -0.000163358, 7.9913e-06, -1.23352e-08, 1.02777e-09),
}  # fmt: skip


def rows(d5, d10, d12, d17, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (23.885, 0.9, 1.80518),  # 1
        (14.144, 4.8, 1.58913),
        (-77.082, 0.1, None),
        (12.763, 2.2, 1.60311),
        (21.082, d5, None),  # 5
        (21.082, 0.6, 1.7725),
        (4.444, 2.3, None),
        (-5.566, 0.7, 1.66547),
        (5.566, 2.0, 1.79925),
        (INF, d10, None),  # 10
        (16.435, 1.65, 1.5145),
        (-34.757, d12, None),
        (-14.996, 0.6, 1.84666),
        (99.132, 1.9, 1.5145),
        (-9.136, 0.1, None),  # 15
        (17.652, 2.8, 1.48749),
        (-10.551, d17, None),
        (INF, 12.0, 1.58913),
        (INF, 3.7, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583698A/table-7")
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
