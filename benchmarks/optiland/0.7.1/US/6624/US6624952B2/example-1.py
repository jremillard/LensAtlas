"""Rear projection lens with a prism that folds the light, 13.03 mm F/2.5, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-9.76522, 3.86082e-06, -9.35113e-10, 6.63642e-14, 9.63688e-17, -1.62059e-20),
    2: (-2.03211, 8.11718e-06, 3.02295e-09, -3.42268e-12, 1.90515e-13, -7.92054e-17),
    10: (5.48721, 5.32928e-06, 4.15957e-09, -1.90724e-10, 1.90515e-13, -7.92054e-17),
    11: (4.68815, 1.6628e-05, 8.8878e-09, -1.48671e-10, 1.30268e-13, 1.56883e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (141.48834, 6.0006, 1.4914),  # 1
    (29.96838, 19.7061, None),
    (161.19465, 3.0, 1.7425),
    (25.98577, 15.9615, None),
    (INF, 58.3635, 1.5168),  # 5
    (INF, 1.9959, None),
    (52.71648, 9.594, 1.71736),
    (-154.22228, 5.2871, None),
    (INF, 18.0934, None),
    (-73.61986, 2.7387, 1.4914),  # 10
    (-99.55909, 2.3085, None),
    (77.27975, 9.253, 1.4931),
    (-30.57623, 0.2, None),
    (-43.15452, 3.8736, 1.75),
    (33.96243, 0.0301, 1.514),  # 15
    (33.96243, 18.3623, 1.5168),
    (-54.57192, 0.2, None),
    (84.69408, 7.4923, 1.66998),
    (-84.70589, 1.6, None),
    (INF, 0.3, 1.5168),  # 20
    (INF, 29.33, 1.66998),
    (INF, 5.0, None),
    (INF, 2.6, 1.5168),
    (INF, 2.727139, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6624952B2/example-1")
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
