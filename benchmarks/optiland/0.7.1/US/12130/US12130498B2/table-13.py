"""Wide-angle lens, 7 elements, 1.427 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (137.589, 0.00013885, -0.00023259, 2.0786e-05, -7.6459e-07, 8.7305e-09),
    4: (-0.8499, 0.016926, -7.6301e-07, 0.00017165, -0.00010212, 4.591e-06),
    7: (-1528.485, 0.00055944, -0.0030745, -0.0059357, -0.00043465, 0.0016975),
    8: (-183.0386, -0.003643, -0.011418, -0.0023543, 0.0008943, 0.0022689),
    10: (2.8083, 0.0033667, -0.0040108, 0.01195, -0.013348, 0.0072063),
    11: (-0.5398, -0.075513, -0.024946, -0.044146, 0.020364, -0.003763),
    12: (15.5885, -0.0079703, 0.00029094, 0.00068125, 6.7224e-05, -2.445e-06),
    13: (-12.3284, 0.000379, 0.001793, 6.2578e-05, -1.1332e-05, 1.189e-06),
    14: (0.779, 0.0076064, 0.00090114, 0.0006038, -0.00012085, 1.7389e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.65, 1.96, 1.77),  # 1
    (4.0, 1.8, None),
    (56.5, 0.79, 1.51),
    (1.4, 1.97, None),
    (10.9, 1.6, 1.92),  # 5
    (-8.2, 0.1, None),
    (10.0, 0.66, 1.51),
    (7.95, 0.16, None),
    (INF, 0.13, None),
    (4.4, 1.93, 1.54),  # 10
    (-1.6, 0.55, 1.64),
    (-18.4, 0.1, None),
    (4.0, 1.66, 1.54),
    (-3.7, 1.05, None),
    (INF, 0.55, 1.52),  # 15
    (INF, 0.23, None),
    (INF, 0.4, 1.52),
    (INF, 0.8, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12130498B2/table-13")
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
