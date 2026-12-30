"""Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.68 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.334, 3.0, 9.50353),
    2: (10.099, 8.582, 9.504796),
    3: (3.5, 18.083, 9.496181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00010114, 1.1364e-06, 9.4656e-09, -4.1171e-10, 2.8296e-12),
    8: (0.0, -0.00049107, -7.1753e-06, -1.9145e-07, -5.3207e-10, -1.4842e-12),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (59.731, 1.614, 1.76743),  # 1
        (6.153, 2.888, None),
        (8.373, 2.279, 1.80518),
        (11.498, d4, None),
        (INF, 1.5, None),  # 5
        (7.178, 3.17, 1.48749),
        (-53.943, 2.203, None),
        (-63.188, 2.041, 1.84506),
        (27.663, 1.109, None),
        (94.851, 2.229, 1.51823),  # 10
        (-14.7, d11, None),
        (INF, 4.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-7")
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
