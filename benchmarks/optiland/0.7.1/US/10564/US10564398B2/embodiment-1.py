"""Wide-angle lens, 6 elements, 2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0042, -0.00018, 4.9e-06, -7.4e-08, 5e-10),
    2: (0.0, -0.0024, -4.6e-05, 0.0002, -2.9e-05, -1.2e-06),
    3: (0.0, 0.043, -0.0083, 0.0013, -0.00011, 4.7e-06),
    4: (0.0, 0.066, -0.018, 0.005, -2.8e-05, -0.00018),
    5: (0.0, 0.014, -0.012, 0.0063, -0.0012, 7e-06),
    6: (0.0, -0.00023, 0.0021, 0.0, 0.0, 0.0),
    8: (0.0, -0.0066, 0.0002, 0.0, 0.0, 0.0),
    9: (0.0, 0.0094, 0.003, -0.0011, 0.00019, 0.0),
    10: (0.0, 0.011, 0.0012, -0.0012, 0.00016, 0.0),
    11: (0.0, 0.013, -0.0012, -0.00012, 2.4e-05, -3.2e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.4, 1.1, 1.53),  # 1
    (2.8, 2.2, None),
    (-3.0, 0.5, 1.53),
    (-48.6, 0.2, None),
    (5.7, 2.3, 1.66),  # 5
    (86.4, 0.2, None),
    (INF, 0.9, None),
    (5.2, 1.6, 1.53),
    (-2.4, 0.1, None),
    (-4.5, 0.5, 1.66),  # 10
    (10.0, 0.2, None),
    (7.1, 1.7, 1.7),
    (-5.6, 0.6, None),
    (INF, 0.2, 1.52),
    (INF, 3.2, None),  # 15
    (INF, 0.4, 1.52),
    (INF, 0.1, None),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564398B2/embodiment-1")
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
