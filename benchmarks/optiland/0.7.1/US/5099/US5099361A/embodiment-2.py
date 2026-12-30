"""Projection lens, 12 elements, 49.82 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.655275, 6.26082e-08, -1.44786e-11, -1.09334e-15),
    2: (36.7907, 0.0, 0.0, 0.0),
    3: (0.440304, 1.26898e-08, 6.34832e-12, 9.28375e-15),
    4: (-0.0241861, 1.66124e-07, 4.34466e-10, 5.61828e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (104.034, 11.0, 1.49384),  # 1
    (466.78, 5.0, None),
    (73.295, 2.0, 1.49384),
    (26.295, 11.0, None),
    (121.495, 2.21, 1.52555),  # 5
    (29.715, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 36.89, None),  # 15
    (-62.109, 2.66, 1.61075),
    (213.114, 7.8, None),
    (847.406, 10.3, 1.68083),
    (-95.951, 0.63, None),
    (121.641, 10.45, 1.77622),  # 20
    (-255.505, 4.5, None),
    (INF, 41.1, 1.51825),
    (INF, -0.7021814, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5099361A/embodiment-2")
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
