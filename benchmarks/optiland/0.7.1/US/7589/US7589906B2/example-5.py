"""Zoom lens, 8 elements, 7.9 to 22.8 mm, f/2.88 to 5.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d13, d17
    1: (16.28, 5.85, 0.91, 1.269379),
    2: (2.77, 6.0, 8.23, 1.276401),
    3: (1.45, 6.03, 10.31, 1.254128),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.7941, 0.0012748, -2.16773e-05, 4.67321e-07, -4.93431e-09),
    6: (-2.02521, -0.000155242, -4.67749e-06, -4.59994e-07, 1.07536e-08),
    11: (0.0, -0.000379452, -9.23099e-05, 1.12599e-05, -7.53575e-07),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (87.929, 1.6, 1.882997),  # 1
        (6.087, 1.44, None),
        (9.451, 2.0, 1.805181),
        (36.058, d4, None),
        (INF, 0.8, None),  # 5
        (11.016, 1.82, 1.80238),
        (-27.412, 1.51, 1.84666),
        (14.369, 0.71, None),
        (8.875, 2.35, 1.48749),
        (-8.925, d10, None),  # 10
        (-6.384, 2.0, 1.68378),
        (-4.063, 0.9, 1.882997),
        (-13.262, d13, None),
        (164.676, 1.0, 1.54427),
        (-221.43, 0.5, None),  # 15
        (INF, 2.1, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7589906B2/example-5")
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
