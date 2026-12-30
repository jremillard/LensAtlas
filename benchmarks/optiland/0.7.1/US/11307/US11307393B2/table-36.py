"""Zoom lens, 17 elements, 15.5 to 43.7 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.77  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d22, d29
    1: (1.27, 3.251, 11.988, 14.454, 16.804, 35.592979),
    2: (14.385, 10.741, 4.498, 7.158, 7.047, 50.30802),
    3: (30.919, 13.039, 2.2, 3.0, 2.27, 67.80715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.64346e-06, -2.4787e-09, -4.61506e-13, -7.42412e-17),
    14: (0.0, 3.17941e-06, 4.43317e-09, 0.0, 0.0),
    18: (0.0, -9.1832e-07, 1.42386e-09, 4.71883e-13, 0.0),
    23: (0.0, -4.01194e-06, -2.63557e-10, 0.0, 0.0),
    29: (0.0, 8.71569e-06, 1.73183e-09, 1.40611e-11, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d16, d22, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (199.785, 2.17, 1.89286),  # 1
        (102.0, 4.5, 1.51742),
        (252.412, 0.15, None),
        (73.641, 5.4, 1.6968),
        (462.457, d5, None),  # 5
        (81.668, 1.6, 1.9515),
        (18.244, 10.5, None),
        (-43.0, 1.2, 1.72916),
        (36.802, 6.5, 1.90366),
        (-52.61, d10, None),  # 10
        (-40.0, 0.9, 1.788),
        (36.096, 4.02, 1.85478),
        (-110.287, d13, None),
        (-172.999, 1.3, 1.80139),
        (30.0, 3.2, 1.6727),  # 15
        (141.865, d16, None),
        (INF, 1.4, None),
        (45.066, 5.0, 1.88202),
        (-104.442, 0.2, None),
        (40.401, 6.8, 1.43875),  # 20
        (-39.367, 1.2, 2.0509),
        (102.564, d22, None),
        (39.054, 5.0, 1.59201),
        (-142.331, 6.804, None),
        (57.37, 4.0, 1.90043),  # 25
        (-169.112, 0.2, None),
        (-721.402, 1.1, 1.883),
        (19.345, 6.5, 1.4971),
        (-84.51, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11307393B2/table-36")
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
