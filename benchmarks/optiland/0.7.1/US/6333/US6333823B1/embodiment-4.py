"""Zoom lens, 9 elements, 8.14 to 22.99 mm, f/2.8 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d21
    1: (2.145, 21.025, 10.69, 9.737, -0.001096),
    2: (11.242, 11.928, 2.614, 17.814, -0.002847),
    3: (11.046, 12.124, 0.887, 19.54, -0.002638),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-1.0, -1.42e-05, 7.928e-09, -1.696e-09),
    16: (-1.0, -0.0001255, -4.355e-06, 0.0),
}  # fmt: skip


def rows(d2, d8, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (23.984, 5.444, 1.48749),  # 1
        (158.247, d2, None),
        (24.611, 1.4, 1.834),
        (7.416, 4.41, None),
        (-22.119, 1.3, 1.6968),  # 5
        (25.415, 1.221, None),
        (18.05, 2.619, 1.80518),
        (-273.62, d8, None),
        (INF, d9, None),
        (14.806, 2.6, 1.6691),  # 10
        (-42.91, 0.1, None),
        (7.828, 2.7, 1.48749),
        (47.357, 0.036, None),
        (22.821, 1.2, 1.84666),
        (7.174, 2.173, None),  # 15
        (11.058, 2.2, 1.6691),
        (7.547, d17, None),
        (57.793, 2.2, 1.80518),
        (-20.11, 1.9, None),
        (INF, 1.4, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-4")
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
