"""Projection lens for a television tube, 91.7 mm, F/1.03. Optiland 0.7.1.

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
DISTANCE = 1012.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.089e-07, -1.273e-10, -2.537e-14, 7.044e-18),
    10: (0.0, -2.598e-06, -8.189e-10, -1.981e-12, 1.53e-15),
    11: (0.0, -1.504e-06, -9.033e-10, -1.314e-12, 1.252e-15),
    12: (-1.0, 7.593e-07, -1.745e-09, 7.887e-13, -1.996e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (73.26, 13.57, 1.589),  # 1
    (127.47, 3.38, None),
    (101.44, 5.0, 1.49),
    (122.79, 7.65, None),
    (828.0, 5.0, 1.717),  # 5
    (135.7, 14.52, None),
    (75.4, 25.67, 1.697),
    (-92.39, 4.0, 1.717),
    (-211.69, 25.52, None),
    (-3302.63, 6.0, 1.49),  # 10
    (-228.92, 28.0, None),
    (-36.93, 4.0, 1.489),
    (-55.0, 4.7, 1.437),
    (INF, 10.3, 1.54),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4989961A/example-4")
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
print(json.dumps(out))
