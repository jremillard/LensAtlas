"""Zoom lens, 8 elements, 30.86 to 87.5 mm, f/4.6 to 10.1. Optiland 0.7.1.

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

POSITIONS = {  # d12, d16
    1: (10.2, 6.59274),
    2: (2.9, 33.884987),
    3: (0.82, 55.985928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 9.86757e-05, 7.76743e-07, 5.96621e-09, -4.81533e-12),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (15.049, 1.53, 1.712995),  # 1
        (51.417, 0.75, None),
        (-17.189, 1.5, 1.806098),
        (18.285, 0.41, None),
        (60.465, 1.99, 1.701536),  # 5
        (-16.269, 0.2, None),
        (59.375, 2.14, 1.48749),
        (-17.45, 0.9, 1.882997),
        (-33.825, 1.08, None),
        (INF, 1.0, None),  # 10
        (-53.65, 1.68, 1.51633),
        (-12.99, d12, None),
        (-98.172, 2.71, 1.58306),
        (-43.218, 4.32, None),
        (-8.88, 1.2, 1.712995),  # 15
        (-36.615, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493142B1/example-5")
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
