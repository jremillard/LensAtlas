"""Zoom lens, 9 elements, 39.14 to 104.88 mm, f/4.1 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d18
    1: (3.06, 13.53, 6.000596),
    2: (10.06, 6.39, 23.237536),
    3: (15.42, 1.25, 50.390463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.338, 1.03e-05, -3.79e-08, 1.22e-09, -2.83e-11),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (29.11, 1.3, 1.84666),  # 1
        (22.29, 0.5, None),
        (18.14, 2.3, 1.48749),
        (102.18, d4, None),
        (INF, 2.1, None),  # 5
        (-15.71, 2.45, 1.48749),
        (165.2, 1.0, None),
        (155.07, 2.5, 1.80518),
        (-39.18, 2.5, None),
        (31.52, 1.4, 1.84666),  # 10
        (13.51, 4.8, 1.58313),
        (-24.33, d12, None),
        (-25.09, 2.5, 1.84666),
        (-17.97, 0.2, None),
        (-25.89, 1.4, 1.713),  # 15
        (-188.79, 4.26, None),
        (-19.44, 1.7, 1.72),
        (-88.56, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831772A/example-1")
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
