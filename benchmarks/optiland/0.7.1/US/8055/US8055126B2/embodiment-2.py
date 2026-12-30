"""Zoom lens, 11 elements, 6.5 to 24 mm, f/3.6 to 4.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d11, d15, d18, d26
    1: (0.4, 6.717, 7.298, 2.243, 1.99672),
    2: (4.058, 3.059, 4.239, 5.302, 2.007561),
    3: (6.717, 0.4, 0.978, 8.563, 1.978988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.81366e-06, -2.08227e-06, 1.38822e-08, -2.65413e-09),
    6: (0.0, 0.000142857, -3.94657e-06, 7.85488e-08, -3.16922e-09),
    7: (0.0, -0.00338605, 0.000444523, -2.98464e-05, 8.20574e-07),
    8: (0.0, -0.00445633, 0.000500197, -3.29147e-05, 7.72672e-07),
    12: (0.0, -0.000228359, -2.61774e-06, 8.22831e-07, -5.0704e-08),
    16: (0.0, -9.12436e-05, 2.89737e-06, 1.52536e-07, -1.33221e-09),
}  # fmt: skip


def rows(d6, d11, d15, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (23.325, 0.6, 1.92286),  # 1
        (9.4077, 1.8, None),
        (INF, 7.8, 1.90366),
        (INF, 0.2, None),
        (12.2587, 2.167, 1.6935),  # 5
        (-17.0405, d6, None),
        (-50.0, 0.65, 1.85135),
        (5.84, 0.808, None),
        (-27.134, 0.4, 1.7859),
        (6.5131, 1.362, 1.92286),  # 10
        (31.0498, d11, None),
        (12.1459, 1.3, 1.6935),
        (-38.2878, 0.2, None),
        (INF, 1.5, None),
        (INF, d15, None),  # 15
        (13.8816, 2.5, 1.58313),
        (-5.6425, 0.4, 1.90366),
        (-9.9494, d18, None),
        (11.5986, 0.4, 2.00069),
        (5.879, 1.7, None),  # 20
        (7.7715, 1.657, 1.48749),
        (INF, 0.5, None),
        (-141.5348, 0.4, 1.6935),
        (76.9597, 7.199, None),
        (INF, 0.3, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8055126B2/embodiment-2")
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
