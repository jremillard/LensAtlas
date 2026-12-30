"""Zoom lens, 16 elements, 1 to 9.67 mm, f/2.88 to 3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21, d28, d30
    1: (0.13, 4.7, 0.38, 1.8, 0.4, 0.987192),
    2: (3.61, 1.22, 1.59, 0.47, 0.53, 0.989008),
    3: (4.59, 0.24, 1.2, 1.0, 0.39, 1.000966),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-1.98576, -0.0166421, 0.00409421, -0.0132089),
    28: (-13.5126, 0.0125669, 0.000271734, -0.0008627),
}  # fmt: skip


def rows(d5, d12, d18, d21, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (9.207, 0.24, 1.84666),  # 1
        (5.733, 0.87, 1.496999),
        (-44.677, 0.03, None),
        (4.736, 0.52, 1.696797),
        (10.801, d5, None),  # 5
        (6.889, 0.13, 1.834807),
        (1.266, 0.77, None),
        (-3.755, 0.11, 1.696797),
        (-45.524, 0.07, None),
        (2.096, 0.48, 1.84666),  # 10
        (47.523, 0.1, 1.834807),
        (2.754, d12, None),
        (INF, 0.31, None),
        (7.107, 0.29, 1.696797),
        (-4.725, 0.11, None),  # 15
        (6.416, 0.39, 1.603112),
        (-2.146, 0.08, 1.84666),
        (-6.123, d18, None),
        (-2.655, 0.28, 1.688931),
        (-1.418, 0.09, 1.51633),  # 20
        (5.761, d21, None),
        (4.185, 0.4, 1.696797),
        (-4.557, 0.03, None),
        (2.353, 0.43, 1.48749),
        (-4.447, 0.09, 1.761821),  # 25
        (3.293, 0.11, None),
        (-68.82, 0.24, 1.583126),
        (-6.503, d28, None),
        (INF, 0.41, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392816B1/example-3")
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
