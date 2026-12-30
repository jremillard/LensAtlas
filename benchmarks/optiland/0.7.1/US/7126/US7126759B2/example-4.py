"""Zoom lens, 16 elements, 17.55 to 53.4 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.88  # no value depends on it

POSITIONS = {  # d7, d15, d21, d28
    1: (40.9588, 1.35, 17.4155, 39.07577),
    2: (15.5365, 12.2553, 13.0928, 41.06452),
    3: (1.75, 23.9017, 6.0581, 51.25642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, -4.0578e-06, -3.1727e-09, -1.9947e-11, 5.7711e-14, -9.4474e-17),
}  # fmt: skip


def rows(d7, d15, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (40.9179, 2.0, 1.8061),  # 1
        (21.9529, 14.9387, None),
        (85.586, 2.0, 1.796681),
        (41.8649, 6.6331, None),
        (-88.8627, 1.3, 1.56907),  # 5
        (79.4414, 3.4131, 1.84666),
        (4482.0238, d7, None),
        (265.624, 4.1124, 1.6968),
        (-53.0226, 1.0, 1.80518),
        (-85.4782, 0.1, None),  # 10
        (48.4579, 1.0, 1.84666),
        (28.3332, 6.0, 1.48749),
        (609.7882, 4.738, None),
        (44.003, 5.8155, 1.6968),
        (-207.968, d15, None),  # 15
        (INF, 1.2, None),
        (132.9964, 4.2981, 1.84666),
        (-24.6683, 1.0, 1.804),
        (52.5868, 2.6051, None),
        (-31.0252, 1.0, 1.804),  # 20
        (108.4429, d21, None),
        (1202.2229, 5.0, 1.49782),
        (-26.9875, 0.1, None),
        (152.4677, 2.7, 1.618),
        (-129.6517, 0.1, None),  # 25
        (54.2036, 6.0, 1.49782),
        (-30.0273, 1.0, 1.84666),
        (-162.9006, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7126759B2/example-4")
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
