"""Zoom lens, 12 elements, 28.84 to 101.06 mm, f/4.3 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d16, d22
    1: (11.13, 1.75, 7.81, 7.326565),
    2: (7.64, 5.63, 3.02, 24.575692),
    3: (0.78, 8.5, 0.72, 51.046114),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (4.915, -0.0001142, -8.696e-07, -1e-08),
    15: (1.178, 2.221e-05, 1.607e-07, 9.896e-10),
}  # fmt: skip


def rows(d5, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-1498.59, 2.6, 1.51741),  # 1
        (-54.39, 0.93, None),
        (-33.62, 1.2, 1.77249),
        (27.91, 2.8, 1.84665),
        (234.39, d5, None),  # 5
        (19.03, 1.0, 1.84665),
        (13.96, 4.0, 1.48749),
        (-20.86, 1.0, 1.84665),
        (-27.47, d9, None),
        (INF, 2.67, None),  # 10
        (-24.77, 1.19, 1.80518),
        (-48.25, 0.36, None),
        (-37.57, 6.88, 1.6779),
        (-12.32, 0.3, None),
        (-19.26, 2.5, 1.58312),  # 15
        (-16.21, d16, None),
        (-32.86, 3.0, 1.76181),
        (-17.84, 0.2, None),
        (-25.77, 1.3, 1.69679),
        (-259.59, 4.6, None),  # 20
        (-14.73, 1.5, 1.71299),
        (152.09, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-10")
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
