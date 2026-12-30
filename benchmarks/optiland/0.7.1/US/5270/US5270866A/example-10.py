"""Zoom lens, 8 elements, 29.2 to 67.1 mm, f/3.4 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (13.16, 10.42, 8.807933),
    2: (3.0, 6.96, 22.60491),
    3: (2.25, 2.8, 39.18407),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 3.833e-05, -1.468e-05, -8.615e-08, 4.011e-10, -2.762e-12, 0.0, 0.0, 0.0),
    16: (0.0, -0.04502, -0.0001211, -2.423e-07, -2.279e-09, -7.527e-11, 6.036e-15, 8.063e-15, -4.076e-17),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-102.9, 1.82, 1.72),  # 1
        (21.35, 0.45, None),
        (16.73, 3.51, 1.68893),
        (32.21, d4, None),
        (27.3, 3.16, 1.57135),  # 5
        (-59.14, 0.43, None),
        (13.17, 2.65, 1.57135),
        (91.04, 0.6, None),
        (-42.82, 3.39, 1.84666),
        (15.57, 0.45, None),  # 10
        (32.62, 2.69, 1.68893),
        (-21.48, 1.27, None),
        (INF, d13, None),
        (-29.25, 3.08, 1.68893),
        (-12.37, 2.11, None),  # 15
        (-43.38, 1.35, 1.66672),
        (-83.38, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
