"""Zoom lens, 6 elements, 6.5 to 21.4 mm, f/2.9 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (20.2, 7.23, 4.39, 0.005506),
    2: (8.41, 11.28, 6.24, 0.020637),
    3: (3.19, 24.57, 3.73, 0.018328),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0343041, -0.00073743963, 0.0026868807, -0.00049548053, -6.6972376e-05, 3.536157e-05, -5.143472e-06, 3.4199689e-07, -8.9507458e-09),
    2: (-4.1590285, -0.00089012942, 0.0042960044, -0.00069820683, -9.4802045e-06, 9.5535816e-06, 3.3181005e-07, -1.3318254e-07, 3.4466571e-09),
    9: (4.8470534, -0.0014566588, -0.0007195529, -0.00025901617, -0.00026392541, 6.489776e-05, -4.8099062e-06, -1.2605963e-06, -1.9996422e-07),
    10: (-12.4740811, -0.0019429562, 0.005069537, -0.0013592615, 5.1675229e-05, -9.3622765e-06, 2.7835884e-06, 3.7131285e-08, 3.6464083e-10),
    11: (0.006853, -0.0034380224, 0.0008199577, 0.00033370902, -0.00025874128, 6.2279941e-05, -4.4904995e-06, -5.8434119e-07, 7.9505063e-08),
    12: (-0.0152997, -0.0049538768, 0.0034075383, -0.0014756441, 0.00038066861, -4.5791521e-05, 2.2471336e-07, 2.6860968e-07, -4.4358639e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-76.2814, 1.3, 1.80348),  # 1
        (7.57, 3.29, None),
        (10.9496, 2.09, 1.92286),
        (18.0475, d4, None),
        (INF, 0.4, None),  # 5
        (6.4101, 4.51, 1.56384),
        (-12.4574, 0.55, 1.84666),
        (-194.5556, 1.75, None),
        (9.0815, 1.0, 1.68893),
        (7.9363, d10, None),  # 10
        (23.2221, 1.72, 1.56865),
        (-9954.0166, d12, None),
        (INF, 1.08, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046452B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
