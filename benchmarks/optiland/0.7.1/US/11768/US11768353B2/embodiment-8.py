"""Miniature camera lens, 4 elements, 2.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.2212, -0.065905, 0.62318, -10.028, 86.871, -462.1, 1521.1, -3017.3, 3301.1, -1529.1),
    3: (99.0, -0.23411, 0.8327, -7.0883, 38.378, -136.51, 312.16, -433.68, 327.9, -101.66),
    4: (-94.9027, -0.68461, 2.7392, -11.557, 26.858, -10.24, -104.56, 277.29, -300.61, 125.04),
    5: (4.3801, -0.8182, 3.2556, -12.392, 34.148, -66.31, 90.339, -81.637, 43.568, -10.33),
    6: (-99.0, -0.33947, 0.49873, 0.86527, -10.634, 39.897, -86.058, 109.36, -75.088, 21.343),
    7: (-1.0454, 0.71129, -2.6584, 9.1759, -23.421, 41.049, -47.502, 34.341, -13.915, 2.3952),
    8: (99.0, -0.58885, 1.1284, -1.4297, 1.0533, -0.34439, -0.034047, 0.062832, -0.018202, 0.0017977),
    9: (-5.3761, -0.28851, 0.39809, -0.40354, 0.26987, -0.11837, 0.033544, -0.0058662, 0.00056831, -2.2891e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.076, None),  # 1
    (1.7241, 0.7336, 1.55),
    (-84.7556, 0.2926, None),
    (6.9499, 0.2466, 1.67),
    (2.4083, 0.2458, None),  # 5
    (500.0, 0.7957, 1.55),
    (-0.6698, 0.03, None),
    (150.0, 0.4077, 1.55),
    (0.6703, 0.5199, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.348, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768353B2/embodiment-8")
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
