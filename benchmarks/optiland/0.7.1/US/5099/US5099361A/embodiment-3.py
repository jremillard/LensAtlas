"""Projection lens, 11 elements, 52.47 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.02749912, 2.548179e-08, -2.056712e-11, -4.319405e-15, 8.811238e-19),
    4: (0.03668809, 1.536691e-07, -1.142634e-11, 8.573753e-13, 2.158643e-16),
    17: (26.37872, 1.858271e-07, 1.334531e-11, 2.612238e-14, 9.178511e-18),
    18: (5.903051, -2.47213e-07, 1.460313e-10, 3.400976e-14, 3.706282e-18),
    20: (-0.9201606, -1.022347e-07, 7.465995e-11, 1.567219e-14, 1.032802e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (148.519, 8.4, 1.51825),  # 1
    (-6939.731, 5.18, None),
    (49.137, 6.0, 1.51825),
    (29.177, 9.37, None),
    (608.86, 2.21, 1.52555),  # 5
    (28.525, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 33.6, None),  # 15
    (-49.674, 2.66, 1.62059),
    (298.959, 6.11, None),
    (-275.028, 10.7, 1.68083),
    (-56.037, 0.25, None),
    (341.327, 11.05, 1.77622),  # 20
    (-103.83, 6.7, None),
    (INF, 43.3, 1.51825),
    (INF, 0.07687786, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5099361A/embodiment-3")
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
