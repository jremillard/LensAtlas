"""Zoom lens, 8 elements, 39.14 to 105.02 mm, f/4.1 to 8.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16
    1: (3.26, 19.39, 7.595069),
    2: (12.73, 8.35, 30.115502),
    3: (17.82, 1.09, 63.676095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 3.05e-05, -4.33e-08, 1.09e-13, -7.96e-16),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-91.94, 1.2, 1.84666),  # 1
        (-630.47, 0.15, None),
        (26.37, 2.5, 1.48749),
        (-129.17, d4, None),
        (INF, 1.4, None),  # 5
        (-18.04, 0.7, 1.48749),
        (19.12, 1.0, None),
        (18.05, 1.7, 1.80518),
        (67.41, 3.35, None),
        (24.37, 1.0, 1.84666),  # 10
        (10.88, 4.7, 1.58313),
        (-21.46, d12, None),
        (-22.5, 3.2, 1.84666),
        (-16.87, 0.83, None),
        (-17.99, 1.3, 1.713),  # 15
        (258.8, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831772A/example-6")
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
