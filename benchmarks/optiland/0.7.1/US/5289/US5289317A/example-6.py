"""Zoom lens, 8 elements, 28.8 to 78 mm, f/3.6 to 8.6. Optiland 0.7.1.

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
    1: (10.5, 12.7, 8.085425),
    2: (5.75, 4.09, 33.60426),
    3: (1.0, 2.5, 52.06831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -2.34e-07, -1.07e-07, 1.78e-09, -1.58e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-71.65, 1.7, 1.7725),  # 1
        (18.3, 2.65, None),
        (22.2, 4.64, 1.68893),
        (171.88, d4, None),
        (49.94, 3.0, 1.51633),  # 5
        (-43.75, 0.15, None),
        (14.25, 3.08, 1.56384),
        (235.18, 0.45, None),
        (-46.18, 5.03, 1.80518),
        (15.53, 0.31, None),  # 10
        (26.56, 3.3, 1.6668),
        (-23.33, 1.0, None),
        (INF, d13, None),
        (-39.19, 3.16, 1.585),
        (-17.18, 3.71, None),  # 15
        (-12.98, 1.5, 1.7725),
        (-146.58, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5289317A/example-6")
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
