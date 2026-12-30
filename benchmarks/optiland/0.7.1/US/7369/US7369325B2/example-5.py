"""Zoom lens, 11 elements, 6.78 to 64 mm, f/2.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d12, d20, d22, d26
    1: (1.3689, 20.74528, 6.62965, 1.44574, 2.711583),
    2: (25.19752, 5.28682, 10.39618, 4.94473, 2.711226),
    3: (29.72851, 0.82364, 21.82119, 0.73813, 2.710621),
}

ASPHERES = {  # surface: K, A6, A8
    8: (-0.0503, 3.7543e-07, 6.1721e-10),
    14: (-2.5496, -3.7369e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (78.3046, 1.2, 1.94595),  # 1
        (39.4002, 0.6, None),
        (37.6247, 3.6, 1.433852),
        (-129.9339, 0.1, None),
        (40.4267, 2.5, 1.79504),  # 5
        (222.2431, d6, None),
        (300.6396, 1.0, 1.76684),
        (6.7469, 2.5, None),
        (-15.8263, 1.0, 1.816),
        (148.8853, 0.3, None),  # 10
        (17.4512, 2.0, 1.808095),
        (-72.2994, d12, None),
        (INF, 0.5, None),
        (13.2112, 2.1, 1.58313),
        (-23.8964, 0.1, None),  # 15
        (5.7501, 2.8, 1.49782),
        (33.7455, 1.0, 1.85026),
        (5.0095, 1.1, None),
        (-199.5773, 1.7, 1.49782),
        (-16.5396, d20, None),  # 20
        (11.8839, 1.7, 1.49782),
        (36.0583, d22, None),
        (INF, 1.65, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369325B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
