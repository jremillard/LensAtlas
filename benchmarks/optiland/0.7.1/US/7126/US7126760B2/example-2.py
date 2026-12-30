"""Zoom lens, 15 elements, 4.628 to 36.874 mm, f/1.656 to 2.823. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d22, d27, d30
    1: (1.0, 35.0, 12.4, 2.0, 3.388861),
    2: (27.8, 8.2, 9.141, 5.259, 3.389001),
    3: (31.5, 4.5, 9.667, 5.259, 2.863772),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (1.19362, 3.38265e-05, 1.2921e-07, -5.83703e-10),
    11: (1.19362, -3.38265e-05, -1.2921e-07, 5.83703e-10),
    16: (-0.132081, -1.36623e-05, -1.84002e-08, 0.0),
    17: (-0.132081, 1.36623e-05, 1.84002e-08, 0.0),
    26: (-1.40836, -3.04113e-05, 8.76971e-08, 0.0),
    27: (-1.40836, 3.04113e-05, -8.76971e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (-325.774, 2.5, 1.84665),  # 1
        (68.993, 7.85, 1.49699),
        (-149.075, 0.2, None),
        (91.846, 4.7, 1.806),
        (-715.534, 0.2, None),  # 5
        (41.916, 5.3, 1.83499),
        (109.233, d7, None),
        (109.233, 1.0, 1.83499),
        (9.832, 6.0, None),
        (-22.69, 1.35, 1.60602),  # 10
        (22.69, 1.35, None),
        (25.818, 3.6, 1.84665),
        (-25.818, 1.0, 1.83401),
        (INF, d14, None),
        (INF, 2.5, None),  # 15
        (24.702, 3.0, 1.5145),
        (-24.702, 0.8, None),
        (INF, 1.05, 1.80518),
        (60.0, 3.5, None),
        (-23.127, 1.0, 1.6968),  # 20
        (23.127, 1.8, 1.84665),
        (INF, d22, None),
        (28.398, 3.0, 1.48749),
        (-28.398, 1.0, 1.84665),
        (54.75, 1.0, None),  # 25
        (14.961, 4.5, 1.5145),
        (-14.961, d27, None),
        (INF, 20.0, 1.58913),
        (INF, 3.0, 1.51633),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126760B2/example-2")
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
