"""Zoom lens, 11 elements, 5.23 to 49.87 mm, f/1.68 to 2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21
    1: (0.48, 20.42, 5.302, 4.0, 0.877706),
    2: (14.787, 6.113, 1.514, 7.788, 0.877529),
    3: (18.602, 2.298, 5.366, 3.936, 0.877319),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.580477, -4.67515e-05, -9.60256e-05, 7.17586e-06, -2.78379e-06, -1.68451e-06, 8.8239e-07, -1.53509e-07, 7.95386e-09),
    15: (-0.083924, -0.00023336, 0.000312605, -6.67354e-05, 8.84521e-06, -5.59827e-06, 2.38151e-06, -4.26365e-07, 2.59202e-08),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (56.8516, 1.11, 1.84666),  # 1
        (24.8838, 5.55, 1.497),
        (-63.8774, 0.1, None),
        (21.1367, 3.11, 1.67003),
        (79.9995, d5, None),  # 5
        (67.5283, 0.67, 1.804),
        (7.3506, 2.78, None),
        (-9.4119, 0.65, 1.8061),
        (9.4119, 2.5, 1.92286),
        (-40.0974, d10, None),  # 10
        (11.3115, 4.592, 1.48749),
        (-11.3115, 2.287, 1.834),
        (-32.5901, d13, None),
        (12.3065, 4.584, 1.58913),
        (-23.5061, 0.857, None),  # 15
        (INF, 3.88, 1.72825),
        (7.2979, 0.2, None),
        (8.5135, 3.43, 1.51633),
        (-30.538, d19, None),
        (INF, 4.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7180681B2/embodiment-1")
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
