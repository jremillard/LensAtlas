"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16, d24
    1: (1.39433, 10.65401, 9.16699, 1.11173, -0.0001456539),
    2: (7.48045, 4.56789, 6.29425, 3.98447, -0.0003707339),
    3: (10.04622, 2.00212, 1.5, 8.77872, -0.001363599),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00045208, -1.4652e-06, -1.0836e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (29.7134, 3.0, 1.51633),  # 1
        (-687.1405, d2, None),
        (20.4521, 1.0, 1.7725),
        (6.2487, 4.1029, None),
        (-12.5841, 1.0, 1.48749),  # 5
        (11.4821, 1.8, 1.84666),
        (24.9471, d7, None),
        (INF, 1.0, None),
        (21.612, 1.5, 1.51633),
        (79.6944, d10, None),  # 10
        (8.9316, 2.9722, 1.6968),
        (70.0748, 0.7855, None),
        (-30.9127, 1.0, 1.84666),
        (16.6505, 0.5284, None),
        (21.2083, 3.0, 1.713),  # 15
        (-11.0045, d16, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),
        (INF, 4.22, 1.617),  # 20
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 2.5653, None),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-10")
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
