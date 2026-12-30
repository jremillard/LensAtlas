"""Reproduction lens, 3 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.7216907, -1.283505e-06, 1.15519e-09, -1.509582e-11),
    2: (-13.9218207, 1.537746e-05, 4.118181e-09, 3.143229e-13),
    3: (0.0272158, -1.815969e-05, 8.323786e-10, 4.492697e-13),
    4: (-0.1434858, 1.098808e-06, 1.456882e-09, 9.761226e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.1, 19.47, 1.4923),  # 1
    (57.6, 2.81, None),
    (-27.79, 3.62, 1.5883),
    (100.23, 0.36, None),
    (INF, 7.61, None),  # 5
    (210.4, 8.97, 1.7162),
    (-43.9, 83.7081, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6259570B1/example-2")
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
print(json.dumps(out))
