"""Zoom lens, 16 elements, 8 to 76.8 mm, f/2.26 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d14, d25, d31, d33
    1: (1.0, 33.096, 3.447, 1.0, 1.996371),
    2: (26.812, 4.442, 7.126, 9.2, 1.992088),
    3: (42.672, 1.0, 17.213, 1.334, 1.984939),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 7.9711e-06, -2.6704e-08, -4.8577e-11),
    24: (0.0, -0.0007393, 4.7872e-06, -2.3504e-07),
    25: (0.0, -0.000172, 1.1137e-05, -1.3472e-07),
    31: (0.0, -1.3164e-05, -3.4066e-07, 3.9948e-09),
}  # fmt: skip


def rows(d5, d14, d25, d31, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (88.161, 1.0, 1.834),  # 1
        (45.205, 7.701, 1.4931),
        (-932.575, 0.1, None),
        (44.823, 5.511, 1.4931),
        (999.77, d5, None),  # 5
        (39.542, 0.8, 1.7545),
        (10.617, 7.125, None),
        (-19.096, 1.687, 1.80741),
        (-16.075, 0.8, 1.6228),
        (35.348, 0.1, None),  # 10
        (25.88, 4.174, 1.84666),
        (-28.581, 0.561, None),
        (-21.228, 0.8, 1.7985),
        (-107.562, d14, None),
        (INF, 0.8, None),  # 15
        (9.362, 3.491, 1.4931),
        (146.788, 1.852, None),
        (9.017, 2.692, 1.4931),
        (411.223, 0.318, None),
        (-48.225, 0.8, 1.70055),  # 20
        (12.689, 0.435, None),
        (11.089, 1.214, 1.7985),
        (14.207, 0.598, None),
        (48.907, 0.8, 1.744),
        (16.219, d25, None),  # 25
        (19.962, 1.747, 1.7545),
        (156.771, 0.88, None),
        (-24.38, 1.683, 1.7545),
        (-13.735, 0.116, None),
        (-13.467, 4.997, 1.75),  # 30
        (-26.567, d31, None),
        (INF, 3.0, 1.5168),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6462886B1/example-3")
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
