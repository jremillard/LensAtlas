"""Zoom lens, 7 elements, 5.816 to 17.425 mm, f/2.77 to 5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (16.026, 4.612, 3.26, 1.136089),
    2: (7.298, 11.097, 2.397, 1.123129),
    3: (1.65, 20.149, 2.099, 1.109869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.780185, 7.44081e-06, 4.90696e-07, -2.4458e-08, 3.97293e-10),
    6: (-0.172315, -0.000148634, -4.38984e-06, 3.50644e-07, -1.69741e-08),
    13: (0.0, -7.76937e-05, 8.93374e-06, -4.34486e-07, 8.55719e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (206.431, 1.5, 1.75016),  # 1
        (5.701, 2.641, None),
        (11.48, 1.73, 1.84666),
        (29.922, d4, None),
        (INF, 0.9, None),  # 5
        (7.625, 1.68, 1.80431),
        (97.314, 0.954, None),
        (11.929, 1.4, 1.7725),
        (-35.487, 0.7, 1.84666),
        (5.473, 0.657, None),  # 10
        (INF, 1.2, 1.834),
        (-17.928, d12, None),
        (17.116, 1.8, 1.66556),
        (-86.399, d14, None),
        (INF, 2.3, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7023623B2/embodiment-2")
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
