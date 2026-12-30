"""Projection lens, 12 elements, 49.98 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (30.64228, 3.424168e-07, 1.524318e-12, 2.578158e-15, -1.657459e-17),
    18: (-15.40423, -1.423166e-07, 2.421751e-10, 9.010286e-14, 6.174771e-17),
    20: (-102.3903, -2.301108e-07, 1.076672e-10, -1.514403e-15, -3.385086e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (97.304, 8.4, 1.51825),  # 1
    (419.135, 5.18, None),
    (71.654, 6.0, 1.51825),
    (34.797, 7.04, None),
    (373.1, 2.21, 1.52555),  # 5
    (27.138, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 33.6, None),  # 15
    (-47.158, 2.66, 1.62059),
    (234.453, 6.11, None),
    (-282.754, 10.7, 1.68083),
    (-50.375, 0.25, None),
    (387.424, 11.05, 1.77622),  # 20
    (-89.653, 6.7, None),
    (INF, 43.3, 1.51825),
    (INF, 0.09213272, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5099361A/embodiment-7")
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
