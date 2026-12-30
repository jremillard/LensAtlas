"""Zoom lens, 8 elements, 9 to 50 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19
    1: (0.2, 1.5, 44.923, 11.99989),
    2: (25.761, 12.99, 7.872, 11.9999),
    3: (40.95, 1.5, 4.173, 11.99985),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.3854, -1.415e-05, -3.1479e-07, 5.4335e-09),
    17: (-1.2792, 3.7765e-05, -2.0596e-06, 6.1381e-08),
}  # fmt: skip


def rows(d4, d8, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (55.5187, 1.9286, 1.76182),  # 1
        (32.2957, 1.2036, None),
        (33.9371, 11.0, 1.726),
        (-1560.0207, d4, None),
        (61.7642, 1.5869, 1.51633),  # 5
        (16.6743, 6.7, None),
        (-29.0782, 0.8891, 1.48749),
        (32.3847, d8, None),
        (53.5427, 2.5921, 1.84666),
        (134.3113, d10, None),  # 10
        (INF, 1.8313, None),
        (18.3673, 4.8176, 1.834),
        (-99.426, 4.0269, None),
        (-14.4882, 1.3794, 1.76182),
        (12.7882, 0.401, None),  # 15
        (13.0966, 4.8312, 1.72916),
        (-11.9825, 1.0, None),
        (INF, 5.3, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-25")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
