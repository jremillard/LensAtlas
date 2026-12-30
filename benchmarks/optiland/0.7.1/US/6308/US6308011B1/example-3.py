"""Zoom lens, 7 elements, 5.31 to 15.48 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (16.32, 3.13, 4.028741),
    2: (4.28, 12.7, 4.030653),
    3: (2.16, 17.63, 4.022976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.340169, -0.000133861, -1.36714e-06, -7.05455e-08, 7.88209e-10),
    13: (-54.8777, 0.000503052, 6.319e-07, 2.78813e-06, -1.45021e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.533, 1.4, 1.6935),  # 1
        (7.356, 1.61, None),
        (24.185, 0.8, 1.83481),
        (6.235, 1.48, None),
        (8.201, 2.2, 1.84666),  # 5
        (17.475, d6, None),
        (INF, 1.5, None),
        (6.775, 3.5, 1.834),
        (-35.043, 0.14, None),
        (-16.513, 1.9, 1.84666),  # 10
        (6.452, 1.13, None),
        (8.6, 2.0, 1.6935),
        (-39.95, d13, None),
        (12.4, 1.4, 1.51823),
        (119.143, 0.65, None),  # 15
        (INF, 3.44, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6308011B1/example-3")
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
