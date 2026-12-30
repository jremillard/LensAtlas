"""Zoom lens, 14 elements, 35 to 106 mm, f/3.9 to 7.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d10, d19, d25
    1: (1.1, 5.82, 3.51, 16.84, 5.01045),
    2: (2.38, 4.53, 14.32, 8.5, 22.274538),
    3: (4.06, 2.85, 28.26, 1.99, 45.277865),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.569, 1.26e-05, 1.04e-09, -1.93e-09),
}  # fmt: skip


def rows(d2, d5, d10, d19, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-79.23, 2.5, 1.48749),  # 1
        (-53.54, d2, None),
        (-62.78, 2.0, 1.76182),
        (-39.42, 1.3, 1.63854),
        (36.74, d5, None),  # 5
        (30.48, 1.0, 1.84666),
        (22.22, 3.8, 1.48749),
        (-240.21, 0.3, None),
        (36.74, 2.8, 1.60311),
        (-166.62, d10, None),  # 10
        (-18.91, 0.87, 1.64769),
        (-123.06, 1.0, None),
        (INF, 1.0, None),
        (-156.26, 0.7, 1.48749),
        (42.83, 1.8, 1.84666),  # 15
        (-36.5, 4.97, None),
        (46.04, 1.1, 1.84666),
        (13.31, 5.9, 1.58313),
        (-27.43, d19, None),
        (-33.93, 3.2, 1.84666),  # 20
        (-19.8, 0.2, None),
        (-23.32, 1.3, 1.7432),
        (-249.42, 3.9, None),
        (-24.35, 1.5, 1.72),
        (-128.73, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5691851A/example-9")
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
