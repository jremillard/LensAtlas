"""Zoom lens, 12 elements, 10.3 to 24.3 mm, f/3.2 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d7, d13, d17, d22
    1: (25.67, 1.25, 11.81, 36.577963),
    2: (9.76, 7.82, 5.25, 48.269043),
    3: (3.81, 11.19, 1.88, 59.951175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.34783e-05, -4.58852e-08, 7.33713e-11, -6.89739e-14, 2.96011e-17),
    5: (0.0, 1.36829e-05, -1.55276e-07, 2.28744e-10, 5.21833e-14, 1.89902e-15),
    22: (0.0, 3.53195e-05, 1.69354e-07, -5.14294e-11, 1.65007e-12, 4.84168e-14),
}  # fmt: skip


def rows(d7, d13, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (10448.091, 3.4, 1.693501),  # 1
        (18.781, 15.15, None),
        (-100.501, 1.2, 1.772499),
        (20.147, 0.16, 1.52421),
        (19.787, 1.41, None),  # 5
        (22.166, 5.3, 1.805181),
        (97.935, d7, None),
        (124.556, 0.95, 1.834807),
        (17.063, 2.62, 1.51633),
        (-83.672, 1.01, None),  # 10
        (INF, 0.8, None),
        (28.856, 2.9, 1.517417),
        (-38.63, d13, None),
        (-26.466, 1.13, 1.772499),
        (71.048, 0.2, None),  # 15
        (36.519, 3.09, 1.72825),
        (-221.184, d17, None),
        (18.118, 6.74, 1.43875),
        (-55.417, 0.15, None),
        (97.831, 1.0, 1.834807),  # 20
        (14.055, 7.2, 1.48749),
        (-35.924, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075730B2/embodiment-6")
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
