"""Projection television lens corrected for color, with 5 lenses, f = 134.4 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.33, -5.94e-08, -1.21e-12, -2.11e-16, 3.21e-21),
    4: (-1.0, 1.43e-07, -1.69e-11, -2.48e-16, 1.58e-19),
    8: (-5.18, 3.98e-08, 5.14e-11, -9.59e-15, 5.04e-19),
    9: (-5.6, -4.59e-06, 1.83e-09, -5.93e-13, 5.13e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (358.451, 12.726, 1.491),  # 1
    (450.038, 107.114, None),
    (110.407, 39.615, 1.491),
    (-153.955, 0.005, None),
    (-186.891, 8.767, 1.59),  # 5
    (181.986, 0.136, None),
    (88.753, 33.59, 1.491),
    (-196.93, 71.639, None),
    (-55.316, 2.5, 1.491),
    (INF, 10.09225, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-5")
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
