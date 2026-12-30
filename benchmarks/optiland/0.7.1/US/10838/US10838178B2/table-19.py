"""Miniature camera lens, 6 elements, 1.388 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0020841, -0.0001109, 1.5683e-06, 2.317e-08, 0.0),
    4: (0.0, -9.6472e-05, 0.0014463, -0.00056505, 0.00010393, -8.6359e-06),
    5: (0.0, -0.0040725, 0.00052324, -0.00018026, 1.3374e-05, 0.0),
    6: (0.0, 0.00052658, 5.1197e-05, -1.0891e-05, 1.6486e-06, 0.0),
    8: (0.0, 0.0037412, -0.0001316, 0.00021307, -1.6162e-05, 0.0),
    9: (0.0, 0.02132, -0.0059363, 0.0015932, -0.00016788, 0.0),
    10: (0.0, -0.0065266, -0.0055678, 0.0014265, -0.00018418, 0.0),
    11: (0.0, -0.024169, 0.00094425, -5.5436e-05, -1.5717e-05, 0.0),
    12: (0.0, -0.008086, -5.6801e-05, 7.9345e-05, -5.9582e-06, 0.0),
    13: (0.0, 0.0066753, 0.00047984, -2.2e-05, 1.6964e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.915, 1.5, 1.744),  # 1
    (5.598, 2.681, None),
    (5000.0, 0.71, 1.544),
    (2.82, 2.717, None),
    (-4.875, 2.0, 1.64),  # 5
    (-3.804, 2.676, None),
    (INF, 0.995, None),
    (4.458, 1.7, 1.544),
    (-3.525, 0.413, None),
    (-6.606, 0.64, 1.64),  # 10
    (2.76, 0.253, None),
    (3.42, 2.8, 1.59201),
    (-3.0, 0.16, None),
    (INF, 0.7, 1.5168),
    (INF, 2.063, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838178B2/table-19")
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
