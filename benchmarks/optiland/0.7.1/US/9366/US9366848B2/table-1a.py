"""Wafer lens of six parts, 2.062 mm f/2.4, 72 degrees, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0401, 0.1107, 1.2978, -12.442, 56.9838, -92.4287, 0.0),
    6: (-9.7415, 0.1749, -0.9057, 13.2694, -56.1152, 82.5919, 0.0),
    7: (-100.4827, -1.4587, 9.7403, -52.2031, 180.5617, -322.0565, 220.9903),
    11: (-3.2628, -0.5035, 0.619, -1.5338, 5.3121, -4.2196, 0.0),
    12: (-45.3328, -0.4151, -0.8226, 2.5778, -2.2566, 0.5994, 0.0),
    16: (-4.2694, -0.4152, 0.3979, -0.2988, 0.1338, -0.0291, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.015, 0.244, 1.511),  # 1
    (INF, 0.0, None),
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.02, 1.595),  # 5
    (5.521, 0.308, None),
    (-1.88, 0.02, 1.595),
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.345, 1.52),  # 10
    (-0.715, 0.038, None),
    (1.679, 0.046, 1.52),
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.026, 1.52),  # 15
    (0.597, 0.476, None),
    (INF, 0.4, 1.517),
    (INF, 0.04, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9366848B2/table-1a")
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
out["ttl"] = None  # this program cannot calculate it
print(json.dumps(out))
