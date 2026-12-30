"""Zoom lens, 7 elements, 6.78 to 19.33 mm, f/1.96 to 3.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (11.77, 7.74, 0.8, 0.505353),
    2: (5.18, 10.13, 2.44, 0.496701),
    3: (1.15, 14.95, 4.14, 0.508354),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00120467, -3.77105e-05, 8.31782e-07, -9.81491e-09, 5.46771e-11),
    2: (0.0, 0.001341, -3.05456e-05, -1.6228e-07, 2.33953e-08, -2.23641e-10),
    7: (0.0, -0.000513225, -2.99283e-06, 7.30923e-08, -4.31509e-09, 0.0),
    8: (0.0, 0.00065362, -3.25133e-06, 1.51177e-07, 0.0, 0.0),
    13: (0.0, -0.00203194, -0.000281251, 2.90448e-05, -8.59119e-07, -3.68943e-09),
    14: (0.0, -0.00255278, -0.000149009, 1.67952e-05, -4.93972e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.346, 1.2, 1.80139),  # 1
        (6.706, 2.92, None),
        (9.22, 1.65, 1.80518),
        (22.664, 1.53, None),
        (-10.558, 0.6, 1.713),  # 5
        (-239.406, d6, None),
        (6.127, 2.64, 1.5924),
        (-17.843, 0.1, None),
        (9.432, 0.6, 1.84666),
        (5.43, 2.72, None),  # 10
        (-21.877, 1.3, 1.497),
        (-7.458, d12, None),
        (-18.253, 0.8, 1.60717),
        (-46.532, d14, None),
        (INF, 0.64, 1.54892),  # 15
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7626768B2/embodiment-21")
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
