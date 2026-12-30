"""Symmetric wide-angle copying lens, 140 mm F/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -8.5055e-08, 3.9236e-11, -2.9988e-14, 1.1059e-16, 0.0),
    2: (0.0, 6.774e-19, 3.3808e-19, 4.8368e-20, 4.1627e-17, 2.1617e-19),
    16: (0.0, -6.774e-19, -3.3808e-19, -4.8368e-20, -4.1627e-17, -2.1617e-19),
    17: (0.0, 8.5055e-08, -3.9236e-11, 2.9988e-14, -1.1059e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-312.646, 2.186, 1.584),  # 1
    (261.032, 1.285, None),
    (30.741, 7.19, 1.762),
    (58.754, 2.213, None),
    (39.344, 2.014, 1.683),  # 5
    (23.101, 3.248, None),
    (61.378, 5.282, 1.72),
    (128.474, 3.902, None),
    (INF, 3.902, None),
    (-128.474, 5.282, 1.72),  # 10
    (-61.378, 3.248, None),
    (-23.101, 2.014, 1.683),
    (-39.344, 2.213, None),
    (-58.754, 7.19, 1.762),
    (-30.741, 1.285, None),  # 15
    (-261.032, 2.186, 1.584),
    (312.646, 255.047, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-6")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
