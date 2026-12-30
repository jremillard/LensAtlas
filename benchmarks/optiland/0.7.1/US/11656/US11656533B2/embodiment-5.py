"""Telephoto lens, 5 elements, 28.2 mm, f/4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0001977, 4.23e-06, 0.0, 0.0),
    3: (0.0, 0.0002213, -2.304e-06, 0.0, 0.0),
    4: (0.0, -0.00157, -1.751e-05, 1.241e-06, 0.0),
    5: (0.0, -0.0009404, -1.275e-05, 1.475e-06, 0.0),
    6: (0.0, 0.0004302, -3.136e-05, 0.0, 0.0),
    7: (0.0, 0.0008809, -1.951e-05, 0.0, 0.0),
    8: (0.0, -0.0001094, -4.476e-05, 7.647e-07, 9.472e-08),
    9: (0.0, -0.002198, 0.000479, -3.889e-05, 1.121e-06),
    10: (0.0, -0.002414, 0.000632, -3.91e-05, -5.745e-08),
    11: (0.0, 0.0003584, -5.577e-05, 4.458e-05, -7.033e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.485, None),  # 1
    (11.36, 3.0, 1.544),
    (-17.655, 1.453, None),
    (-50.473, 1.66, 1.65),
    (16.752, 1.8, None),  # 5
    (25.575, 2.824, 1.535),
    (-6.783, 0.15, None),
    (-12.136, 1.335, 1.65),
    (-7.813, 0.03, None),
    (-14.778, 0.822, 1.535),  # 10
    (4.414, 10.51, None),
    (INF, 0.3, 1.517),
    (INF, 2.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11656533B2/embodiment-5")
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
