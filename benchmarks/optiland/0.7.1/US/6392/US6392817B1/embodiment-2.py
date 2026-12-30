"""Zoom lens, 13 elements, 1 to 2.84 mm, f/2.88 to 2.92. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d18, d22
    1: (0.13, 1.1, 0.53, 0.81, 0.3710717),
    2: (0.67, 0.56, 0.36, 0.98, 0.3710341),
    3: (1.03, 0.2, 0.39, 0.95, 0.3752381),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-9.48459, -0.0584372, 0.176173, -2.61393, 21.3105, -28.6457),
    18: (-2.34704, 0.00227029, 0.0225307, -0.222551, 0.413005, 0.345104),
}  # fmt: skip


def rows(d5, d10, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (4.684, 0.16, 1.84666),  # 1
        (2.356, 0.86, 1.48749),
        (-29.02, 0.03, None),
        (2.037, 0.54, 1.804),
        (7.688, d5, None),  # 5
        (14.342, 0.09, 1.882997),
        (0.653, 0.33, None),
        (-4.359, 0.08, 1.517417),
        (0.727, 0.39, 1.84666),
        (2.729, d10, None),  # 10
        (2.01, 0.23, 1.58313),
        (-1.94, 0.14, None),
        (INF, d13, None),
        (-2.628, 0.08, 1.84666),
        (1.363, 0.34, 1.719995),  # 15
        (-3.364, 0.03, None),
        (3.68, 0.29, 1.6935),
        (-1.822, d18, None),
        (INF, 0.19, 1.5168),
        (INF, 0.2, 1.55232),  # 20
        (INF, 0.12, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392817B1/embodiment-2")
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
