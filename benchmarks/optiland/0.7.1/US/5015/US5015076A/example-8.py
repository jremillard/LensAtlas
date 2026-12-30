"""Projection television lens, 8 lenses, F/1.2, f = 136.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1042.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.06844e-07, -3.87241e-13, -3.18224e-15, -1.51116e-18),
    12: (0.0, -2.96426e-07, 1.03691e-10, 3.70839e-14, -2.93265e-18),
    13: (-0.397428, 3.29946e-07, -4.53491e-11, 7.43436e-14, -2.90521e-17),
    14: (1.12002, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (192.317, 14.0, 1.71641),  # 1
    (-1893.531, 1.0, None),
    (82.736, 15.0, 1.69686),
    (174.442, 8.5, None),
    (2117.169, 4.5, 1.7049),  # 5
    (74.059, 56.0, None),
    (96.682, 23.0, 1.59161),
    (-136.337, 1.2, None),
    (-134.911, 3.5, 1.62443),
    (-284.008, 42.26, None),  # 10
    (3693.241, 7.0, 1.49425),
    (-186.46, 20.49, None),
    (-78.2, 7.0, 1.49425),
    (-85.41, 5.0, None),
    (-71.409, 3.0, 1.62443),  # 15
    (INF, 20.8, 1.41),
    (INF, 7.0, 1.5423),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015076A/example-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
