"""Miniature camera lens, 3 elements, 2.06 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.3997, -0.14933, 1.3064, -15.624, 17.483, -122.13, 0.0, 0.0),
    3: (-30.0, -1.0022, -6.4357, 36.118, -77.136, -186.95, 0.0, 0.0),
    4: (-26.581, -1.5624, 4.6415, -12.439, 235.49, -887.52, 0.0, 0.0),
    5: (-1.0, -0.43331, 4.0499, 6.1344, 70.603, -147.76, 0.0, 0.0),
    6: (-1.0, -1.3087, -2.4324, 16.875, -94.124, 180.86, -497.64, 613.5),
    7: (-0.39061, -0.44343, 0.11347, -0.11546, 0.010894, -0.035398, -0.016754, 0.019255),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.065, None),  # 1
    (0.713, 0.348, 1.544),
    (17.913, 0.094, None),
    (-2.701, 0.204, 1.65),
    (INF, 0.302, None),  # 5
    (-26.455, 0.72, 1.544),
    (2.485, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.249, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-9")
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
