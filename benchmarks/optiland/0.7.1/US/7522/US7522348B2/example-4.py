"""Zoom projection lens, 11 elements, 0.996 to 1.196 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d17, d19, d23
    1: (0.962, 0.789, 0.181, 0.122, 0.011, -0.008025933),
    2: (0.826, 0.625, 0.482, 0.12, 0.011, -0.009581358),
    3: (0.715, 0.476, 0.77, 0.093, 0.011, -0.01238933),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-3.8879369, 0.053877776, -0.28640881, -0.14059855, 1.2757781, -1.0470261, 0.0071822822, -0.10928494, 0.35055314),
    4: (-1.753787, 0.098741174, -0.9982375, 1.3718067, -0.41445488, -0.12740256, 0.029208377, -0.65345847, 0.66518209),
    18: (-1.5061858, 0.0, 0.051671237, -0.099309339, 0.10060856, 0.038960305, -0.02867638, 0.013189145, 0.0087113197),
    19: (0.9415364, 0.0, 0.10215868, -0.020234633, -0.014358487, 0.12342509, -0.054236291, 0.046812977, -0.0053168623),
}  # fmt: skip


def rows(d4, d8, d12, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (6.653, 0.079, 1.62041),  # 1
        (1.039, 0.285, None),
        (0.909, 0.122, 1.53159),
        (0.64, d4, None),
        (4.502, 0.184, 1.834),  # 5
        (-9.588, 0.011, None),
        (4.124, 0.192, 1.7859),
        (-7.178, d8, None),
        (-9.193, 0.058, 1.84666),
        (6.307, 0.36, None),  # 10
        (3.74, 0.167, 1.6968),
        (-3.399, d12, None),
        (2.361, 0.053, 1.58913),
        (1.28, 0.227, None),
        (-0.984, 0.058, 1.69895),  # 15
        (1.921, 0.346, 1.62041),
        (-1.663, d17, None),
        (8.487, 0.248, 1.53159),
        (-2.749, d19, None),
        (3.856, 0.371, 1.62041),  # 20
        (-1.936, 0.643, None),
        (INF, 1.391, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522348B2/example-4")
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
