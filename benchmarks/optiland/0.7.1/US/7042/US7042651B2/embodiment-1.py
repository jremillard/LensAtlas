"""Zoom lens, 7 elements, 3.33 to 9.25 mm, f/2.8 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (6.03, 0.8, 1.46, 0.4950963),
    2: (3.17, 1.62, 3.5, 0.4883359),
    3: (0.8, 3.87, 3.62, 0.4909642),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0041458, -0.00023179, 9.7435e-06),
    4: (0.0, 2.7101e-05, -0.00010163, -5.6436e-06),
    6: (0.0, -0.0010502, -0.00014347, -2.0548e-05),
    10: (0.0, 0.010709, 0.0011991, 0.00053274),
    12: (0.0, 0.0020691, -0.0010907, 0.00010683),
    14: (0.0, 0.0024658, -1.4889e-05, -1.5349e-07),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-6.02, 0.5, 1.6204),  # 1
        (3.5, 0.72, None),
        (6.52, 0.9, 1.7552),
        (47.5, d4, None),
        (INF, 0.0, None),  # 5
        (3.24, 1.33, 1.5638),
        (-10.45, 0.1, None),
        (5.04, 0.97, 1.6204),
        (-6.14, 0.5, 1.74),
        (4.51, d10, None),  # 10
        (-8.12, 0.5, 1.4875),
        (5.29, d12, None),
        (7.26, 1.45, 1.6204),
        (-6.05, 0.1, None),
        (INF, 1.44, 1.5477),  # 15
        (INF, 0.8, None),
        (INF, 0.6, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-1")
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
