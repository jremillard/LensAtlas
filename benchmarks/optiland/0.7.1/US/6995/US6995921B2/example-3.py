"""Zoom lens, 8 elements, 5.97 to 16.86 mm, f/2.6 to 4.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.901, 3.7, 4.517, 1.000399),
    2: (8.018, 8.581, 4.685, 1.000399),
    3: (1.5, 18.198, 3.494, 1.00019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000374529, -7.07111e-06, 3.3108e-07, -2.12578e-08, 4.72698e-10, -1.41429e-12, -1.23287e-13, 1.26129e-15),
    8: (0.0, -9.27221e-05, -2.00691e-07, -5.99813e-08, 1.95311e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000117533, 1.28941e-05, -1.26885e-06, 6.09645e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.91397e-05, 3.80313e-06, -1.67517e-07, 3.09028e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (59.839, 1.2, 1.7725),  # 1
        (9.437, 1.51, None),
        (16.832, 1.2, 1.8061),
        (7.14, 2.99, None),
        (15.218, 2.65, 1.74077),  # 5
        (-7565.401, d6, None),
        (INF, 1.0, None),
        (9.387, 1.88, 1.7725),
        (86.781, 1.75, None),
        (19.477, 2.9, 1.80518),  # 10
        (5.0, 2.76, 1.5168),
        (11.679, 0.31, None),
        (32.514, 1.46, 1.62299),
        (-28.433, d14, None),
        (16.631, 1.84, 1.58913),  # 15
        (73.885, d16, None),
        (INF, 1.43, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995921B2/example-3")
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
