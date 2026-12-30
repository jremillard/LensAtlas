"""Zoom lens, 9 elements, 39.08 to 174.76 mm, f/5.76 to 13.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d17
    1: (3.13, 0.98, 12.15, 10.220605),
    2: (10.44, 0.82, 5.0, 35.238106),
    3: (13.5, 1.92, 0.84, 87.006024),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 5.43833e-05, 3.65425e-07, -9.33234e-09, 9.66944e-11),
    15: (0.0, -0.000108577, -4.13973e-07, -8.98172e-10, -5.71439e-11),
}  # fmt: skip


def rows(d4, d7, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-32.489, 0.9, 1.84666),  # 1
        (-47.759, 0.15, None),
        (22.054, 2.7, 1.48749),
        (-92.359, d4, None),
        (-24.841, 0.8, 1.772499),  # 5
        (235.686, 1.6, 1.755199),
        (-27.374, d7, None),
        (-34.607, 2.3, 1.518229),
        (-9.669, 0.8, 1.834),
        (-43.928, 1.78, None),  # 10
        (INF, 1.2, None),
        (49.79, 3.1, 1.583126),
        (-14.33, d13, None),
        (-95.746, 2.8, 1.58306),
        (-29.846, 2.58, None),  # 15
        (-10.474, 1.2, 1.712995),
        (216.915, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940663B2/example-2")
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
