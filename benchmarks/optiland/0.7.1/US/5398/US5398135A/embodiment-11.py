"""Zoom lens, 7 elements, 39 to 101.7 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (12.52, 9.039733),
    2: (7.13, 29.09309),
    3: (3.8, 61.41963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.822497, 1.02437e-05, -4.52117e-09, 7.21944e-10, 1.28617e-11),
    9: (-328.19672, 5.22697e-05, 5.86355e-07, 3.3818e-09, 4.38237e-11),
    10: (0.002008, -1.06276e-06, 1.07564e-07, -1.07332e-08, 1.33536e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (20.188, 2.24, 1.5231),  # 1
        (97.366, 1.2, None),
        (-17.041, 2.17, 1.883),
        (44.952, 0.1, None),
        (30.832, 3.75, 1.5263),  # 5
        (-23.87, 1.25, None),
        (35.188, 3.3, 1.497),
        (-16.612, d8, None),
        (-95.812, 5.04, 1.53172),
        (-15.856, 1.31, None),  # 10
        (-10.791, 1.5, 1.6968),
        (-30.956, 2.58, None),
        (-12.502, 1.5, 1.497),
        (-80.21, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-11")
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
