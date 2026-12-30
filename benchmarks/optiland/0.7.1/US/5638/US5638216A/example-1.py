"""Zoom lens, 11 elements, 1 to 9.47 mm, f/1.4 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d23
    1: (0.15, 3.57, 1.24, 0.8165099),
    2: (1.73, 1.99, 0.79, 1.271694),
    3: (3.3, 0.41, 1.25, 0.820955),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0132723, -5.94487e-06, 3.86631e-05),
}  # fmt: skip


def rows(d5, d11, d16, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (6.603, 0.1967, 1.80518),  # 1
        (3.8169, 1.0328, 1.60311),
        (-75.7805, 0.0328, None),
        (3.4121, 0.5574, 1.51633),
        (8.8864, d5, None),  # 5
        (4.8227, 0.1311, 1.7725),
        (1.2116, 0.5492, None),
        (-2.0406, 0.1311, 1.6968),
        (2.0406, 0.1967, None),
        (2.5445, 0.3279, 1.84666),  # 10
        (27.7549, d11, None),
        (INF, 0.3279, None),
        (3.0949, 0.8197, 1.58313),
        (-4.2972, 0.1639, None),
        (-5.667, 0.1639, 1.70154),  # 15
        (-19.0067, d16, None),
        (4.3705, 0.1311, 1.84666),
        (1.9434, 0.918, 1.48749),
        (-4.467, 0.0246, None),
        (3.2347, 0.4754, 1.48749),  # 20
        (-22.6183, 0.9836, None),
        (INF, 0.6557, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5638216A/example-1")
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
