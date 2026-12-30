"""Zoom lens, 8 elements, 5.5 to 16.5 mm, f/2.55 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (14.16, 5.0, 1.0, 1.486673),
    2: (5.41, 5.82, 8.36, 1.479921),
    3: (1.41, 1.2, 18.44, 1.476706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00021059, -1.67585e-06, 4.93547e-08, -4.92258e-10),
    10: (0.0, -0.000582318, -1.82948e-05, 5.23222e-07, -1.10775e-07),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (29.871, 0.8, 1.7433),  # 1
        (7.483, 1.57, None),
        (33.658, 0.8, 1.804),
        (8.073, 2.14, None),
        (11.586, 1.61, 1.846659),  # 5
        (35.803, d6, None),
        (7.04, 2.08, 1.696797),
        (55.063, 1.2, None),
        (INF, 0.5, None),
        (8.72, 1.47, 1.7433),  # 10
        (38.584, 0.7, 1.84666),
        (5.563, d12, None),
        (14.954, 1.57, 1.48749),
        (-70.426, d14, None),
        (10.861, 2.3, 1.563839),  # 15
        (49.455, 2.0, None),
        (INF, 2.61, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-2")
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
