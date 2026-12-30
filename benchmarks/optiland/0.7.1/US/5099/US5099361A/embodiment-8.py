"""Projection lens, 12 elements, 50.09 mm, f/2.8. Optiland 0.7.1.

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
    1: (0.9525501, 2.216984e-07, -4.500812e-11, 1.270679e-14, -2.481052e-18),
    17: (31.54613, 5.889586e-07, -5.654111e-10, 5.498361e-14, 2.77564e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (100.392, 8.4, 1.51825),  # 1
    (203.275, 5.18, None),
    (39.627, 6.0, 1.51825),
    (24.889, 12.47, None),
    (566.809, 2.21, 1.52555),  # 5
    (29.209, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 33.6, None),  # 15
    (-49.808, 2.66, 1.62059),
    (275.553, 6.11, None),
    (-519.026, 10.7, 1.68083),
    (-60.159, 0.25, None),
    (250.814, 11.05, 1.77622),  # 20
    (-108.683, 6.7, None),
    (INF, 43.3, 1.51825),
    (INF, 0.04157505, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5099361A/embodiment-8")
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
