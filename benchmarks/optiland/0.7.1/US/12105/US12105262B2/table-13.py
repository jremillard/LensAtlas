"""Camera lens, 5 elements, 15.9306 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.977, -0.0006034, -9.035e-06, -7.674e-08, -1.465e-09, -5.151e-11),
    2: (0.302, -0.0006981, -1.309e-05, 1.753e-08, -1.438e-08, 7.641e-11),
    9: (-36.0, -0.0005213, -7.54e-06, 1.559e-06, -9.919e-08, 2.828e-09),
    10: (99.217, -0.0004031, 1.231e-05, 3.37e-07, -1.39e-08, 5.553e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.8164, 2.3276, 1.53),  # 1
    (6.8556, 1.3133, None),
    (INF, 5.1329, None),
    (45.4639, 4.6157, 1.62),
    (-13.4185, 0.1, None),  # 5
    (9.4441, 3.2218, 1.64),
    (-38.3398, 3.6207, 1.73),
    (8.361, 2.5338, None),
    (-79.0868, 5.3552, 1.69),
    (83.2104, 0.8558, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 0.5243, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-13")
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
