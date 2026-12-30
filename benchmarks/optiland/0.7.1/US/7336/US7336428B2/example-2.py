"""Zoom lens, 8 elements, 3.99 to 18.288 mm, f/2.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (26.74, 5.18, 2.52),
    2: (9.6, 12.57, 2.4),
    3: (1.5, 28.03, 2.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.753, 5.55177e-05, 6.78542e-06, -8.75312e-08, 3.00839e-10),
    4: (-0.154, -0.000278544, 7.01729e-06, -1.42051e-07, -3.5935e-10),
    8: (-2.029, 4.38908e-05, -2.45433e-07, -8.67387e-09, 4.57999e-10),
    15: (26.077, -0.000419155, 3.06327e-05, -1.13473e-06, 3.54518e-09),
    16: (-3.248, -0.000266612, 8.09076e-05, -3.64091e-06, 7.64667e-08),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (118.807, 1.31, 1.7725),  # 1
        (8.809, 2.41, None),
        (18.035, 1.39, 1.7433),
        (7.941, 3.1, None),
        (15.161, 3.0, 1.84666),  # 5
        (44.116, d6, None),
        (INF, 0.5, None),
        (12.553, 2.0, 1.7433),
        (-1072.915, 0.47, None),
        (14.652, 2.88, 1.7725),  # 10
        (116.69, 2.58, 1.84666),
        (7.579, 0.66, None),
        (28.801, 1.98, 1.48749),
        (-13.779, d14, None),
        (25.196, 3.23, 1.497),  # 15
        (-20.772, d16, None),
        (INF, 0.76, 1.54771),
        (INF, 0.44, None),
        (INF, 0.4, 1.51633),
        (INF, 0.6, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7336428B2/example-2")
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
