"""Zoom lens, 11 elements, 3.01 to 68.915 mm, f/1.688 to 3.355. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 21.74, 8.12, 2.0, 3.535935),
    2: (16.925, 5.515, 2.629, 7.491, 3.537313),
    3: (20.316, 2.124, 8.12, 2.0, 3.555943),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-11.7995, -0.00220951, 0.000133194, -1.25908e-05, 5.36379e-07),
    11: (0.17661, -0.000265165, 6.26544e-07, 1.06422e-07, 1.35942e-10),
    12: (0.1056, 0.0006235, 4.29405e-06, 6.88052e-08, 2.80861e-10),
    15: (-30.3169, 0.00052127, -9.10874e-06, -8.92635e-07, 3.69895e-08),
    17: (0.12809, -0.000123533, 2.35203e-05, -2.46202e-06, 9.65532e-08),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (38.45, 0.9, 1.80518),  # 1
        (20.52, 5.1, 1.58913),
        (-183.44, 0.15, None),
        (18.54, 2.7, 1.60311),
        (46.73, d5, None),  # 5
        (46.73, 0.6, 1.805),
        (4.34, 2.75, None),
        (-8.67, 1.0, 1.60602),
        (5.5, 2.3, 1.80518),
        (65.8, d10, None),  # 10
        (7.74, 4.0, 1.5145),
        (-8.86, 0.3, None),
        (-16.83, 0.6, 1.58387),
        (19.85, d14, None),
        (16.72, 2.8, 1.54324),  # 15
        (-4.9, 0.7, 1.58387),
        (-13.59, d17, None),
        (INF, 2.8, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710933B2/example-2")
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
