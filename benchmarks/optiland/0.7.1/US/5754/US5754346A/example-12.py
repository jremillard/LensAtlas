"""Zoom lens, 9 elements, 1 to 12.4 mm, f/1.85 to 2.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d15, d21
    1: (0.17, 4.69, 2.28, 0.926082),
    2: (3.37, 0.64, 1.29, 2.762145),
    3: (4.75, 0.26, 1.99, 1.062179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.133355, -0.00735256, -0.000294738, -0.000209849, 5.67115e-05),
}  # fmt: skip


def rows(d6, d12, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (29.149, 0.26, 1.84666),  # 1
        (6.291, 0.24, None),
        (9.593, 0.79, 1.72),
        (-29.057, 0.04, None),
        (4.813, 0.82, 1.72),  # 5
        (62.318, d6, None),
        (8.941, 0.17, 1.7725),
        (1.557, 0.65, None),
        (-3.481, 0.15, 1.72),
        (1.884, 0.22, None),  # 10
        (2.39, 0.52, 1.84666),
        (11.855, d12, None),
        (INF, 0.33, None),
        (5.509, 0.76, 1.58313),
        (-4.896, d15, None),  # 15
        (3.075, 0.17, 1.84666),
        (1.666, 0.04, None),
        (1.721, 0.83, 1.48749),
        (-3.168, 1.09, None),
        (INF, 1.09, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754346A/example-12")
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
