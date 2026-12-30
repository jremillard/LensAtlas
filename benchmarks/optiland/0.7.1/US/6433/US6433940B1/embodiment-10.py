"""Zoom lens, 10 elements, 39.29 to 164.905 mm, f/4.95 to 12.88. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d18
    1: (3.4214, 14.55169, 8.39751),
    2: (12.38821, 7.39524, 31.47837),
    3: (16.45077, 3.27562, 78.2821),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.708, 4.9153e-05, -1.4374e-08, 8.6252e-11, 9.4428e-11),
    14: (-10.9468, -7.3774e-05, 2.4231e-06, -1.4086e-08, 1.2143e-10),
}  # fmt: skip


def rows(d4, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-46.4813, 1.5, 1.84666),  # 1
        (-72.0162, 0.15, None),
        (23.9772, 3.8, 1.497),
        (-290.6726, d4, None),
        (-21.2421, 1.45, 1.834),  # 5
        (11.5296, 3.55, 1.72825),
        (96.4682, 0.12, None),
        (19.4334, 3.8916, 1.80809),
        (15.9101, 3.0, 1.51742),
        (-63.2316, 0.15, None),  # 10
        (28.6858, 2.45, 1.51633),
        (-20.4382, 0.5, None),
        (INF, d13, None),
        (-19.3623, 0.15, 1.52288),
        (-28.3069, 2.3, 1.80809),  # 15
        (-18.3891, 3.2463, None),
        (-9.7, 1.6, 1.72916),
        (-59.3087, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-10")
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
