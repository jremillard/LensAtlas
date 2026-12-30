"""Zoom lens, 26 elements, 5.72 to 45.77 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 29
EPD = 0.29  # no value depends on it

POSITIONS = {  # d18, d25, d28, d48
    1: (1.04, 37.87, 3.76, 8.509812),
    2: (28.92, 6.81, 6.94, 8.507293),
    3: (36.41, 2.49, 3.76, 8.51213),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.20797e-07, 4.03237e-11, -1.12248e-13, 7.20739e-17),
    18: (0.0, 4.53343e-07, 1.04984e-10, -1.46159e-13, 1.14652e-16),
}  # fmt: skip


def rows(d18, d25, d28, d48):
    """Surfaces 1 to 48: radius, thickness, index."""
    return [
        (125.853, 2.4, 1.77621),  # 1
        (53.278, 21.45, None),
        (489.912, 2.0, 1.60548),
        (74.729, 15.49, None),
        (-283.348, 2.0, 1.62287),  # 5
        (116.147, 0.2, None),
        (93.586, 10.18, 1.81265),
        (420.585, 4.13, None),
        (-1465.234, 14.78, 1.51825),
        (-70.278, 0.2, None),  # 10
        (-297.369, 14.89, 1.48915),
        (-45.835, 2.2, 1.80642),
        (-126.754, 12.7, None),
        (87.235, 2.2, 1.81265),
        (59.71, 14.41, 1.49845),  # 15
        (-84.486, 0.2, None),
        (46.68, 7.55, 1.62287),
        (142.07, d18, None),
        (38.267, 1.0, 1.88814),
        (17.455, 5.81, None),  # 20
        (153.983, 0.8, 1.80811),
        (49.447, 5.47, None),
        (-18.171, 0.8, 1.77621),
        (43.398, 3.41, 1.93306),
        (-62.995, d25, None),  # 25
        (-26.199, 0.9, 1.77621),
        (29.282, 3.7, 1.81265),
        (-786.13, d28, None),
        (INF, 2.3, None),
        (-369.12, 3.88, 1.53532),  # 30
        (-34.188, 0.15, None),
        (95.175, 10.11, 1.57392),
        (-22.019, 1.5, 1.88814),
        (-57.565, 14.0, None),
        (63.627, 6.2, 1.50349),  # 35
        (-241.89, 0.15, None),
        (88.509, 6.9, 1.50349),
        (-68.214, 0.15, None),
        (-172.36, 1.75, 1.88814),
        (34.188, 9.4, 1.50229),  # 40
        (-52.472, 0.15, None),
        (-261.12, 1.6, 1.83932),
        (28.109, 8.7, 1.48915),
        (-64.422, 0.15, None),
        (31.768, 5.0, 1.51356),  # 45
        (INF, 3.27, None),
        (INF, 55.5, 1.51825),
        (INF, d48, None),  # 48
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545818B2/example-6")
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
