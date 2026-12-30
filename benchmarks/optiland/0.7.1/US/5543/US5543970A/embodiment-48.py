"""Zoom lens, 8 elements, 6.7 to 37.9 mm, f/2.06 to 2.249. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16, d18
    1: (18.969, 1.0, 1.8, 0.4, 5.5, 0.5354212),
    2: (10.088, 9.881, 1.994, 2.239, 3.467, 0.5372343),
    3: (1.5, 18.469, 3.535, 2.664, 1.501, 0.5371179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00016057, -1.0097e-05, 2.5546e-07, -2.1783e-13, -2.6835e-10),
    11: (0.0, 0.00016513, 1.2668e-06, -8.7748e-08, 3.0906e-09, 8.9845e-13),
    14: (0.0, 0.00030882, 3.5635e-06, -3.3888e-07, -6.6897e-09, -9.9916e-11),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (19.144, 0.8, 1.84666),  # 1
        (13.184, 0.8, None),
        (13.963, 4.5, 1.713),
        (241.859, d4, None),
        (-50.22, 0.9, 1.7725),  # 5
        (5.968, 3.0, None),
        (-133.427, 2.5, 1.84666),
        (-21.558, d8, None),
        (INF, 1.0, None),
        (14.375, 1.5, 1.60311),  # 10
        (-38.506, d11, None),
        (14.291, 0.9, 1.8335),
        (7.538, 4.0, 1.60311),
        (-11.727, d14, None),
        (100.0, 0.9, 1.7725),  # 15
        (8.771, d16, None),
        (INF, 5.5, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-48")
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
