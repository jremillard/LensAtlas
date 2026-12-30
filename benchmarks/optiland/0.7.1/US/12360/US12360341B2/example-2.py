"""Camera lens, 7 elements, 26.05 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.54224e-05, -4.66804e-08, -1.1066e-08, 8.24552e-11, -1.19318e-12),
    12: (0.0, 0.000345703, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000369614, -4.24378e-07, 5.77254e-08, -1.22381e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.017, 2.97, 1.8322),  # 1
    (21.619, 0.1, None),
    (14.655, 0.8, 1.7847),
    (7.523, 2.3, None),
    (-34.143, 0.6, 1.64769),  # 5
    (10.509, 2.03, 1.883),
    (-198.626, 1.2, None),
    (INF, 1.21, None),
    (31.757, 2.26, 1.883),
    (-13.329, 0.6, 1.62588),  # 10
    (48.214, 0.84, None),
    (-18.0, 1.0, 1.9027),
    (-20.113, 14.89, None),
    (INF, 1.4, 1.51633),
    (INF, 0.75063, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12360341B2/example-2")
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
