"""Zoom lens, 4 elements, 35.8 to 102.8 mm, f/4.6 to 9.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (18.622, 5.396224),
    2: (10.938, 22.8868),
    3: (4.275, 66.44206),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, -0.0001548505, 0.0, -8.0285e-07, 0.0, 3.7916167e-09, 0.0, 4.5141001e-11, 0.0, -1.8750895e-12, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, -0.00012356275, 0.0, -7.3232319e-07, 0.0, 2.2696484e-08, 0.0, -1.9490629e-10, 0.0, -1.0299568e-12, 0.0, 3.0846068e-15, 0.0, 1.5134404e-17),
    5: (0.0, -0.00028556609, 0.0001893556, -4.017857e-05, 4.8400045e-06, 9.4608235e-08, -4.6102655e-08, -7.1891077e-10, 3.1732571e-10, 7.3022533e-12, -1.7633573e-12, 3.3841061e-16, 5.936587e-16, 9.7281019e-17, 1.16619e-17),
    6: (0.0, -0.00030357157, 0.00010308121, -1.3487968e-05, -2.548833e-07, 4.3955091e-08, 5.4688162e-08, -7.9663427e-09, 1.4037371e-11, 3.4733023e-11, -3.910974e-13, -6.52798e-14, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (26.375, 2.5, 1.92248),  # 1
        (18.127, 4.4, None),
        (74.878, 4.9, 1.51763),
        (-13.208, d4, None),
        (-37.055, 3.3, 1.5251),  # 5
        (-22.864, 4.88, None),
        (-11.633, 1.0, 1.7725),
        (-42.323, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5900990A/example-3")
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
