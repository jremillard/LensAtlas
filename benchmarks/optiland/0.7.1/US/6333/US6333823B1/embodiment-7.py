"""Zoom lens for a digital camera, 10 elements, 8.35 to 23.6 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.42  # no value depends on it

POSITIONS = {  # d2, d8, d11, d20, d22
    1: (2.0, 12.232, 9.531, 4.999, 0.0019),
    2: (9.631, 4.601, 6.284, 8.246, 0.0027),
    3: (12.724, 1.508, 0.971, 13.558, 0.0051),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -0.0005272, -6.482e-06, -1.058e-07),
}  # fmt: skip


def rows(d2, d8, d11, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.193, 5.022, 1.48749),  # 1
        (198.129, d2, None),
        (27.829, 1.4, 1.834),
        (7.414, 4.134, None),
        (-43.539, 1.3, 1.788),  # 5
        (16.76, 0.37, None),
        (13.247, 3.2, 1.80518),
        (365.546, d8, None),
        (INF, 10.0, 1.51633),
        (INF, 1.0, None),  # 10
        (INF, d11, None),
        (9.457, 2.973, 1.48749),
        (-65.344, 0.102, None),
        (9.746, 2.661, 1.48749),
        (-811.908, 1.2, 1.84666),  # 15
        (17.006, 1.464, None),
        (25.0, 1.3, 1.6691),
        (12.326, 7.321, None),
        (54.145, 2.0, 1.80518),
        (-323.292, d20, None),  # 20
        (INF, 3.79, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-7")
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
