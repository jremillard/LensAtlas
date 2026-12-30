"""Zoom lens for a digital camera, f = 6.3 to 63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d16
    1: (0.1, 17.67684, 10.77885, 2.00539, 1.42874),
    2: (13.74102, 4.03583, 4.76907, 0.82957, 8.61434),
    3: (16.77684, 1.0, 1.0, 0.5, 12.71297),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-0.074951, -3.07652e-05, -2.7326e-07, 4.69603e-08, 1.73168e-09, 1.01031e-11),
    13: (1.412372, 1.0506e-05, -2.31448e-06, 2.50695e-07, -4.67747e-09, 1.97908e-10),
    16: (19.439153, 0.000382652, 4.48071e-06, -1.61168e-07, 5.81923e-09, 5.31172e-18),
}  # fmt: skip


def rows(d5, d10, d11, d13, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (49.68147, 2.0, 1.755201),  # 1
        (26.46925, 5.102059, 1.587712),
        (-128.90094, 0.1, None),
        (25.12075, 2.839391, 1.600431),
        (56.37644, d5, None),  # 5
        (42.47046, 1.0, 1.773),
        (9.24027, 4.967505, None),
        (-11.58133, 0.8, 1.678),
        (10.55698, 2.470402, 1.805),
        (-4127.2188, d10, None),  # 10
        (INF, d11, None),
        (7.30088, 2.389927, 1.603),
        (10.78903, d13, None),
        (9.02174, 1.812612, 1.805),
        (5.09045, 5.52336, 1.516),  # 15
        (-63.75409, d16, None),
        (INF, 5.801558, 1.516),
        (INF, 8.203371, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7149038B2/embodiment")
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
