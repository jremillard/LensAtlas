"""Zoom lens, 8 elements, 39.8 to 117.769 mm, f/5.572 to 14.526. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (9.2956, 8.412),
    2: (3.5626, 35.166),
    3: (0.95, 71.243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 0.00030023, 1.4291e-06, -6.6594e-09, 3.6308e-09),
    11: (0.0, 0.0007862, -1.6924e-05, 2.3909e-07, -9.2992e-10),
    13: (-38.1604, -0.00079297, 7.3176e-06, 1.1123e-07, -2.4001e-09),
    14: (0.0, -0.00039545, -1.0773e-07, 9.5077e-08, -8.8503e-10),
    15: (0.0, -4.5758e-05, -1.424e-07, -2.7511e-09, 4.398e-10),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-11.1787, 0.6, 1.70626),  # 1
        (-24.6144, 0.2, None),
        (11.5646, 2.7, 1.497),
        (-11.1426, 0.2361, None),
        (-9.9083, 0.77, 1.603),  # 5
        (-12.7012, 0.4047, None),
        (INF, 0.6, None),
        (90.7359, 0.777, 1.741),
        (18.3699, 2.7717, 1.53996),
        (-1652.9569, d10, None),  # 10
        (-18.3019, 1.3211, 1.7859),
        (-68.6109, 0.6422, None),
        (36.4765, 3.6, 1.84666),
        (-151.7592, 4.296, None),
        (-9.0364, 2.0897, 1.7725),  # 15
        (-21.4648, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6396643B1/example-3")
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
