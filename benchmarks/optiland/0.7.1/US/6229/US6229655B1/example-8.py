"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.75 to 3.6. Optiland 0.7.1.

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
    1: (10.224, 1.0, 2.015861),
    2: (5.176, 3.307, 2.029939),
    3: (1.5, 6.708, 1.983848),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00015951, 1.4779e-07, 5.6026e-08),
    14: (0.0, -0.00027776, 2.3365e-06, 1.9731e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.652, 1.2, 1.5834),  # 1
        (8.289, 1.623, None),
        (26.068, 0.9, 1.79271),
        (5.496, 1.179, None),
        (7.356, 1.921, 1.84666),  # 5
        (15.373, d6, None),
        (INF, 1.5, None),
        (7.124, 3.411, 1.85),
        (-11.538, 0.154, None),
        (-8.339, 1.713, 1.72418),  # 10
        (5.686, 0.401, None),
        (10.731, 2.078, 1.7545),
        (-18.326, d13, None),
        (8.148, 3.002, 1.5251),
        (16.995, 0.795, None),  # 15
        (INF, 3.4, 1.54426),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-8")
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
