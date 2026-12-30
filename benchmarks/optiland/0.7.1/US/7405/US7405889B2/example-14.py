"""Zoom lens, 5 elements, 6.66 to 17.35 mm, f/3.27 to 5.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d9
    1: (12.66, 9.8),
    2: (5.55, 13.25),
    3: (1.37, 18.54),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (-0.705, -0.00557868, 3.37216e-05, 4.60028e-05, -4.71414e-06, 1.6155e-07),
    9: (-10.651, 0.0, 0.00353185, 0.000108265, 2.25584e-05, -2.80053e-08),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (37.691, 1.2, 1.80495),  # 1
        (4.45, 2.33, None),
        (8.294, 1.62, 1.84666),
        (16.326, d4, None),
        (INF, -0.26, None),  # 5
        (4.441, 3.89, 1.51603),
        (-9.298, 0.98, 1.8081),
        (-279.238, 0.74, 1.51603),
        (-60.0, d9, None),
        (INF, 0.76, 1.54771),  # 10
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7405889B2/example-14")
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
