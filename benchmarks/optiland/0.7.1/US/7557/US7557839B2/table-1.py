"""Zoom lens, 9 elements, 5.97 to 21.15 mm, f/3.64 to 5.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d17, d19
    1: (20.319, 3.689, 4.352, 1.001604),
    2: (7.783, 9.908, 4.692, 1.003071),
    3: (1.947, 23.459, 2.926, 1.006495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000274941, -5.96021e-06, 1.3088e-07, -9.13094e-09, 2.46942e-10, -8.17608e-12, 1.91779e-13, -2.16482e-15),
    9: (0.0, -0.000119782, -8.77949e-07, 3.16974e-08, -2.60476e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000111643, 1.9195e-07, -1.92037e-08, 9.51534e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 7.18417e-06, 2.144e-06, -8.28991e-08, 1.44842e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.071, 1.2, 1.834),  # 1
        (9.127, 1.65, None),
        (14.907, 1.2, 1.8061),
        (7.003, 2.64, None),
        (12.178, 3.42, 1.80518),  # 5
        (-177.17, 1.0, 1.834),
        (36.115, d7, None),
        (INF, 1.0, None),
        (9.325, 1.96, 1.8042),
        (958.837, 0.81, None),  # 10
        (14.266, 1.69, 1.84666),
        (5.0, 2.58, 1.691),
        (6.522, 0.55, None),
        (31.124, 1.49, 1.48749),
        (-28.355, d15, None),  # 15
        (21.273, 2.06, 1.5168),
        (-50.734, d17, None),
        (INF, 1.43, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7557839B2/table-1")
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
