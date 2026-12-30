"""Zoom lens, 7 elements, 4.414 to 13.501 mm, f/2.82 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (24.68, 0.18, 3.35),
    2: (8.98, 5.91, 3.45),
    3: (2.0, 15.38, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.664, -1.46542e-11, 8.11091e-10, -4.88691e-12, -4.13146e-11),
    6: (-0.006, -0.000290892, 1.51972e-06, -1.20416e-06, 3.30172e-09),
    10: (-4.43, 7.07242e-13, -3.27642e-11, -1.02075e-10, 9.05277e-15),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (63.617, 2.12, 1.6935),  # 1
        (6.538, 3.55, None),
        (11.87, 2.17, 1.84666),
        (19.01, d4, None),
        (INF, 0.8, None),  # 5
        (5.378, 2.86, 1.7725),
        (11.272, 0.69, 1.84666),
        (4.648, 2.91, None),
        (13.776, 2.24, 1.58913),
        (-20.661, d10, None),  # 10
        (14.943, 0.8, 1.84666),
        (7.838, 3.29, 1.7725),
        (-8009.973, d13, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),  # 15
        (INF, 0.8, 1.51633),
        (INF, 1.2, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862408B2/example-4")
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
