"""Miniature camera lens, 7 elements, 4 mm, f/1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.76, -0.00149, 4.78e-06, -2.06e-05, 1.56e-07, 8.28e-08, -3.32e-09),
    4: (-1.17, 0.000612, -0.000365, -3.3e-05, 5.84e-06, -3.85e-07, 9.35e-09),
    5: (-3.94, -0.00504, 0.000154, 1.3e-05, -3.4e-06, 4.81e-07, -3.99e-08),
    6: (-2.15, 0.000988, -6.88e-06, 3.25e-06, 1.03e-06, -1.77e-07, 5.05e-09),
    7: (16.76, 0.00109, -1.86e-05, 3.84e-06, -1.14e-07, -5.82e-09, 1.96e-10),
    8: (-5.87, 0.000586, -6.39e-06, 3.95e-06, 6.2e-08, 3.24e-09, -2.8e-10),
    9: (4.17, 0.00172, -7.37e-05, 9.1e-07, 2.08e-07, -1.28e-08, 3.2e-10),
    10: (-13.82, -0.000661, -2.63e-05, 3.77e-07, -1.84e-07, -5.43e-09, 1.12e-09),
    11: (-5.0, -0.00196, 4.91e-05, 2.18e-06, -4.44e-07, -2.2e-08, 2.21e-09),
    12: (-4.32, 0.0017, -0.000152, 2.37e-05, -1.57e-07, -9.25e-08, 2.91e-09),
    13: (-11.97, -0.00283, 0.000245, -2.75e-06, -6.61e-07, 4.09e-08, -5.23e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.6, 0.97, 1.59),  # 1
    (4.17, 0.97, None),
    (2.84, 1.45, 1.54),
    (2.44, 3.88, None),
    (-4.39, 1.45, 1.64),  # 5
    (-6.08, 0.61, None),
    (19.77, 3.03, 1.81),
    (-9.14, 0.61, None),
    (12.48, 3.03, 1.54),
    (-13.91, 0.24, None),  # 10
    (-27.51, 1.21, 1.66),
    (3.97, 3.64, 1.54),
    (-6.99, 4.192486, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11520141B2/table-5")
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
