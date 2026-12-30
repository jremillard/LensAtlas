"""Zoom lens, 6 elements, 29.72 to 84.39 mm, f/4.6 to 10.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (12.94, 7.415297),
    2: (4.53, 38.00607),
    3: (2.15, 62.643955),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.000227917, -1.23887e-06, -3.52373e-08, 2.3911e-10),
    10: (0.0, 0.0, 2.64322e-07, -7.84775e-09, 7.53613e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-31.131, 1.88, 1.882997),  # 1
        (169.917, 0.38, None),
        (68.562, 6.3, 1.583126),
        (-8.581, 1.5, 1.834807),
        (-13.086, 0.82, None),  # 5
        (-26.188, 3.09, 1.48749),
        (-11.653, 0.75, None),
        (INF, d8, None),
        (-64.313, 3.0, 1.72782),
        (-25.223, 3.97, None),  # 10
        (-10.932, 2.13, 1.804),
        (-119.722, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008953A/example-7")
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
