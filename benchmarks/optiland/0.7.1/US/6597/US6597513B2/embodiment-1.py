"""Zoom lens, 7 elements, 8 to 24 mm, f/2.7 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (17.01, 4.02, 5.47, 0.004797),
    2: (7.85, 10.94, 4.42, -0.006271),
    3: (1.87, 22.08, 2.72, -0.00361),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00030077, -2.6537e-06, 0.0),
    9: (0.0, 0.00023133, 0.0, 0.0),
    13: (0.0, 0.0002251, -3.4352e-06, 2.0734e-09),
    14: (0.0, 0.0003, -5.1e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (24.776, 0.9, 1.883),  # 1
        (8.95, 2.24, None),
        (-51.45, 0.9, 1.834),
        (27.528, 0.84, None),
        (15.465, 2.0, 1.84666),  # 5
        (213.349, d6, None),
        (INF, 1.0, None),
        (7.607, 2.82, 1.58913),
        (-23.232, 0.2, None),
        (17.477, 2.6, 1.804),  # 10
        (-9.499, 1.02, 1.6727),
        (4.856, d12, None),
        (68.003, 2.63, 1.58913),
        (-19.347, d14, None),
        (INF, 2.7, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597513B2/embodiment-1")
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
