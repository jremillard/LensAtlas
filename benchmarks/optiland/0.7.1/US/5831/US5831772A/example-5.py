"""Zoom lens, 8 elements, 39.17 to 104.86 mm, f/3.9 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.06, 17.37, 5.788398),
    2: (11.04, 7.76, 26.28829),
    3: (17.17, 1.14, 55.998748),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.187, 3.85e-05, 1.35e-08, 8.86e-11, 6.34e-12),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-46.0, 1.2, 1.80518),  # 1
        (-88.96, 0.15, None),
        (31.29, 3.0, 1.48749),
        (-71.32, d4, None),
        (INF, 2.0, None),  # 5
        (-19.63, 0.6, 1.60311),
        (13.63, 1.75, 1.834),
        (142.88, 4.14, None),
        (25.17, 1.1, 1.72825),
        (11.07, 4.8, 1.58313),  # 10
        (-24.07, d11, None),
        (-17.15, 3.2, 1.84666),
        (-15.91, 3.4, None),
        (-18.92, 1.7, 1.713),
        (453.5, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831772A/example-5")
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
