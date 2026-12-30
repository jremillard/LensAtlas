"""Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.9, 22.3, 9.02, 1.91),
    2: (5.77, 17.26, 13.18, 0.6),
    3: (11.06, 12.14, 16.22, 0.47),
    4: (20.24, 2.91, 21.07, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -6.4631e-05, 1.0135e-06, 7.3294e-08),
    11: (0.0, 0.00016335, 1.9595e-06, 8.9576e-08),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (34.876, 1.0, 1.84666),  # 1
        (24.378, 3.24, 1.72916),
        (577.538, d3, None),
        (83.1, 0.9, 1.883),
        (8.898, 3.41, None),  # 5
        (-20.543, 0.8, 1.72916),
        (92.199, 0.79, None),
        (22.933, 2.35, 1.84666),
        (-117.115, d9, None),
        (9.483, 3.17, 1.58636),  # 10
        (-29.178, 0.1, None),
        (6.865, 2.22, 1.48749),
        (13.754, 1.49, 1.84666),
        (4.853, d14, None),
        (22.124, 2.8, 1.6968),  # 15
        (-48.024, d16, None),
        (INF, 1.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.8, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853496B2/embodiment-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
