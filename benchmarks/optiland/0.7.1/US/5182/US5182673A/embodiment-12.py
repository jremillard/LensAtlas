"""Zoom lens, 8 elements, 36.501 to 102.009 mm, f/2.91 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (30.306, 8.695978),
    2: (11.851, 18.35902),
    3: (0.8, 34.52926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.100163, -7.71504e-06, -7.48223e-08, 2.27715e-10, -3.21628e-12),
    15: (-0.683131, -2.92199e-05, 9.16265e-08, -2.54835e-09, 8.62893e-12),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-79.3, 0.8, 1.883),  # 1
        (30.882, 0.804, None),
        (32.072, 4.692, 1.76182),
        (8312.033, d4, None),
        (19.371, 5.138, 1.51823),  # 5
        (-110.256, 1.657, None),
        (INF, 0.8, None),
        (27.31, 3.557, 1.51602),
        (-38.223, 0.8, 1.84666),
        (81.35, 4.431, None),  # 10
        (INF, 12.226, None),
        (175.268, 6.711, 1.69895),
        (-11.845, 0.8, 1.883),
        (-93.359, 6.106, None),
        (-10.865, 0.8, 1.497),  # 15
        (-29.498, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-12")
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
