"""Zoom lens, 6 elements, 6.25 to 17.25 mm, f/2.9 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10
    1: (16.93, 6.36),
    2: (10.64, 8.87),
    3: (2.89, 17.38),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.3768198, -0.00011297385, 0.0010626017, -0.00027248054, -5.4556828e-06, 8.4524491e-06, 1.303765e-07, -2.5312792e-07, 1.9750514e-08),
    2: (0.0110541, -0.00026336681, 0.0011715835, -0.00042952706, 1.1259434e-05, 6.885123e-06, 4.6507584e-07, -1.915954e-07, -9.995576e-09),
    9: (-2.424456, 0.0, 0.0010273544, 0.0, -7.2795666e-05, 0.0, -8.5429785e-06, 0.0, -2.6079221e-08),
    10: (-4.894691, 0.0, 0.0035289284, 0.0, -5.1741885e-05, 0.0, -6.2610772e-06, 0.0, -2.2016626e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (167.0997, 1.1, 1.80348),  # 1
        (5.9421, 2.51, None),
        (9.6462, 2.07, 1.92286),
        (17.7149, d4, None),
        (INF, 0.5, None),  # 5
        (6.134, 3.4, 1.744),
        (-6.134, 0.56, 1.72825),
        (9.0753, 0.88, None),
        (6.2072, 1.43, 1.50842),
        (8.1134, d10, None),  # 10
        (45.8165, 1.82, 1.50842),
        (-24.5862, 3.76, None),
        (INF, 0.85, 1.5168),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7164539B2/embodiment-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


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
