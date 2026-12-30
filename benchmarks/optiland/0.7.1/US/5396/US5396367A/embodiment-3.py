"""Zoom lens, 10 elements, 4.343 to 42.375 mm, f/1.854 to 2.534. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.8, 13.26, 4.826, 2.01, 3.382929),
    2: (9.655, 4.405, 0.911, 5.952, 3.331084),
    3: (12.167, 1.893, 3.94, 2.896, 3.382209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.532087, -0.000171823, -1.45803e-05, 8.86719e-07, -3.13821e-08),
    12: (-22.5106, -0.000290632, 2.49169e-06, 5.30822e-07, -2.9566e-08),
    17: (-15.1435, 3.10551e-05, 3.06352e-05, -1.95928e-06, 6.39734e-08),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (36.597, 0.9, 1.80518),  # 1
        (16.852, 4.9, 1.58913),
        (-65.769, 0.12, None),
        (14.11, 2.7, 1.60311),
        (41.278, d5, None),  # 5
        (41.278, 0.6, 1.7725),
        (5.056, 1.91, None),
        (-6.093, 0.8, 1.66547),
        (6.093, 1.79, 1.79927),
        (136.868, d10, None),  # 10
        (7.357, 2.8, 1.60602),
        (-16.959, 0.94, None),
        (41.776, 0.7, 1.80518),
        (9.653, d14, None),
        (7.803, 1.0, 1.79927),  # 15
        (5.4, 3.1, 1.5145),
        (-16.243, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5396367A/embodiment-3")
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
