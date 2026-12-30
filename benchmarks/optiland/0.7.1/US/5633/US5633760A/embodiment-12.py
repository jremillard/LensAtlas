"""Zoom lens, 7 elements, 28.381 to 54.879 mm, f/4 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (11.7219, 7.301111),
    2: (6.1185, 21.022915),
    3: (2.5116, 38.102254),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (10.85, 8.629e-05, 5.315e-07, -6.674e-09, 2.603e-10),
    11: (1.729, 4.247e-05, 8.959e-08, 1.758e-09, 1.048e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-62.79, 1.2558, 1.7424),  # 1
        (24.5871, 0.6279, None),
        (43.4158, 2.2604, 1.7552),
        (-29.5004, 0.9418, None),
        (-21.8611, 1.2558, 1.80384),  # 5
        (18.2856, 2.5116, 1.48749),
        (-18.2311, 1.3814, None),
        (48.1822, 3.3907, 1.5186),
        (-11.3293, 1.507, None),
        (INF, d10, None),  # 10
        (-36.2278, 3.3907, 1.7424),
        (-25.7556, 5.5255, None),
        (-10.4351, 1.2558, 1.58913),
        (-94.1914, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-12")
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
