"""Zoom lens, 5 elements, 36.2 to 101.55 mm, f/4.1 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d11
    1: (1.0, 8.86, 17.11, 6.230554),
    2: (0.93, 8.93, 6.86, 32.152705),
    3: (1.56, 8.3, 2.12, 65.956383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.15008e-05, -2.15803e-07, -1.37123e-09, -5.32786e-12),
    6: (0.0, 3.2254e-05, 1.10695e-07, 0.0, 0.0),
    9: (0.0, -3.64976e-05, -5.06977e-08, -5.04985e-10, -1.03634e-12),
}  # fmt: skip


def rows(d2, d4, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (50.0, 1.5, 1.80518),  # 1
        (46.447, d2, None),
        (28.468, 1.5, 1.85026),
        (21.758, d4, None),
        (60.136, 6.0, 1.43387),  # 5
        (-13.197, 1.0, None),
        (INF, d7, None),
        (-166.8, 3.5, 1.54814),
        (-31.753, 4.83, None),
        (-14.455, 1.7, 1.6968),  # 10
        (147.439, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5365376A/example-6")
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
