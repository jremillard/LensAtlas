"""Zoom lens, 8 elements, 6.61 to 31.69 mm, f/3.83 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (1.12, 12.14, 5.12, 3.12),
    2: (7.07, 6.2, 8.73, 3.64),
    3: (12.08, 1.56, 14.2, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000888562, -3.61869e-05, 7.8329e-07, -6.76838e-09),
    6: (-0.296, 0.000353825, 9.08035e-06, -3.61053e-06, 7.27912e-08),
    10: (-0.166, -0.000320762, 6.33467e-05, 7.37339e-07, 9.18568e-07),
    11: (0.0, 0.00110693, 8.64868e-05, 2.95171e-06, 1.47136e-06),
    15: (-1.49, 5.63156e-05, 4.10541e-06, -1.71153e-07, 3.86818e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (17.291, 0.8, 1.92286),  # 1
        (13.295, 0.32, None),
        (14.516, 3.0, 1.72916),
        (303.29, d4, None),
        (-21.32, 1.0, 1.80495),  # 5
        (4.685, 1.5, None),
        (7.818, 2.16, 1.92286),
        (17.094, d8, None),
        (INF, 0.1, None),
        (5.201, 2.14, 1.58313),  # 10
        (-15.241, 0.1, None),
        (12.714, 1.41, 1.6968),
        (-12.714, 0.84, 1.68893),
        (4.262, d14, None),
        (12.25, 2.42, 1.52542),  # 15
        (-41.64, d16, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.49, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8049970B2/example-6")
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
