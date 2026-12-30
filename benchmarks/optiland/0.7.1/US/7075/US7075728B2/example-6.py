"""Zoom lens, 7 elements, 5.1 to 14.73 mm, f/2.88 to 5.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d12, d14, d18
    1: (13.8, 3.35, 1.8, 0.8043334),
    2: (5.83, 7.19, 1.73, 0.8005488),
    3: (1.0, 13.64, 1.7, 0.8025844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.8405, 0.00017291, -3.1233e-05, 2.7181e-06, -2.0058e-08, -1.5634e-09),
    5: (-4.3682, -0.00034001, -1.8294e-05, 1.8281e-06, -3.4433e-08, -1.2103e-09),
    9: (-4.1442, 0.0062368, -0.00043678, 3.4747e-05, -1.5268e-06, 0.0),
    12: (-1.7502, 0.0091889, 3.6227e-05, -8.4335e-06, 2.1996e-06, 0.0),
    14: (2.0238, 0.00020346, -1.7839e-05, 1.1868e-06, -4.4798e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (36.264, 0.8, 1.83481),  # 1
        (5.784, 2.2, None),
        (33.971, 1.0, 1.497),
        (14.45, 1.8, 1.607),
        (-41.485, d5, None),  # 5
        (INF, 0.35, None),
        (10.975, 1.5, 1.58913),
        (-21.312, 0.2, None),
        (4.227, 2.1, 1.525),
        (-20.068, 0.2, None),  # 10
        (-38.713, 0.9, 1.607),
        (2.889, d12, None),
        (15.309, 1.65, 1.525),
        (-15.08, d14, None),
        (INF, 1.15, 1.5488),  # 15
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075728B2/example-6")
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
