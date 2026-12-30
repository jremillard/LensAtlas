"""Zoom lens, 10 elements, 1 to 7.6 mm, f/1.65 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (0.11, 2.01, 1.1, 0.9464617),
    2: (1.23, 0.89, 0.4, 1.646473),
    3: (1.89, 0.23, 1.1, 0.9695237),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.376999, -0.0450493, 0.124163, -1.11932),
    12: (-0.784385, -0.0421002, 0.0117879, -0.00443213),
}  # fmt: skip


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (5.426, 0.142, 1.80518),  # 1
        (2.61, 0.657, 1.60311),
        (-29.433, 0.021, None),
        (2.307, 0.485, 1.63854),
        (7.08, d5, None),  # 5
        (3.366, 0.071, 1.883),
        (0.786, 0.387, None),
        (-0.932, 0.071, 1.63854),
        (1.293, 0.271, 1.84666),
        (-7.541, d10, None),  # 10
        (INF, 0.2, None),
        (2.096, 0.614, 1.51633),
        (-3.235, d13, None),
        (4.27, 0.085, 1.84666),
        (1.546, 0.5, 1.48749),  # 15
        (-3.407, 0.021, None),
        (4.588, 0.257, 1.48749),
        (-9.046, 0.714, None),
        (INF, 0.721, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5612825A/example-6")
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
