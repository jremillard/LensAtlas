"""Zoom lens, 11 elements, 1 to 12.34 mm, f/1.85 to 2.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 4.44, 2.0, 1.02316),
    2: (2.92, 1.39, 1.22, 2.118806),
    3: (4.75, 0.26, 1.68, 0.952733),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-1.857e-10, 4.377e-07, -1.216e-08, -1.762e-07, -1.076e-05),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (15.447, 0.261, 1.84666),  # 1
        (6.088, 0.277, None),
        (9.229, 0.827, 1.6968),
        (-65.521, 0.044, None),
        (4.816, 0.958, 1.6968),  # 5
        (51.811, d6, None),
        (14.835, 0.174, 1.7725),
        (1.405, 0.631, None),
        (-4.151, 0.152, 1.72),
        (1.991, 0.174, None),  # 10
        (2.304, 0.479, 1.84666),
        (14.433, d12, None),
        (INF, 0.326, None),
        (6.782, 0.653, 1.58313),
        (-3.033, 0.112, None),  # 15
        (-2.25, 0.217, 1.60342),
        (-3.454, d17, None),
        (3.161, 0.174, 1.84666),
        (1.761, 0.74, 1.51633),
        (-6.36, 0.043, None),  # 20
        (50.816, 0.413, 1.48749),
        (-6.79, 1.089, None),
        (INF, 1.089, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-22")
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
