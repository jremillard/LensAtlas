"""Zoom lens, 14 elements, 20.5 to 34 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d17, d26
    1: (19.41514, 3.64652, 1.3, 11.2996, 38.049116),
    2: (12.67603, 8.11874, 3.56689, 9.03271, 40.316044),
    3: (7.0032, 11.05741, 6.30106, 6.29854, 43.050253),
    4: (1.42703, 12.60499, 10.32964, 2.26996, 47.07892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.9675e-06, 7.7738e-09, -1.2284e-11, 1.8402e-14),
}  # fmt: skip


def rows(d8, d11, d13, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (45.0946, 2.5, 1.77279),  # 1
        (18.5508, 12.8994, None),
        (-69.9954, 2.0, 1.78797),
        (52.6057, 3.083, None),
        (-206.1849, 3.0425, 1.75692),  # 5
        (-68.5671, 0.2, None),
        (38.2998, 5.479, 1.75692),
        (71.0594, d8, None),
        (49.2052, 1.2, 1.71736),
        (25.8105, 5.394, 1.5186),  # 10
        (-60.9739, d11, None),
        (50.6519, 2.8567, 1.713),
        (834.2608, d13, None),
        (INF, 2.0, None),
        (-42.6372, 1.2, 1.7481),  # 15
        (34.134, 2.7374, 1.80518),
        (131.5213, d17, None),
        (63.4331, 3.8965, 1.65844),
        (-58.1149, 1.5, None),
        (55.4961, 2.0, 1.7847),  # 20
        (28.4509, 2.2469, None),
        (140.8853, 2.8147, 1.79668),
        (-161.0326, 0.2, None),
        (111.3437, 6.3885, 1.6228),
        (-24.7081, 1.7, 1.86074),  # 25
        (-66.6294, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-5")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
