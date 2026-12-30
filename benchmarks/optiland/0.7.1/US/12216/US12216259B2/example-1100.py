"""Folded telephoto lens for phones, 14.1 mm F/2.43, example 1100. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.555  # um
STOP = 1
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.000519, -1.78e-05, -4.48e-06, -8.07e-08, -1.64e-08, -8.77e-10, -1.34e-10),
    3: (0.0, -0.00112, 0.000233, -4.2e-05, 4.57e-06, -4.19e-07, 2.34e-08, -6.24e-10),
    4: (0.0, -0.00644, 0.000651, -4.4e-05, 2.04e-06, 8.43e-08, 7.98e-09, -1.44e-09),
    5: (0.0, -0.000221, -0.000415, 3.01e-05, 1.9e-05, -3.57e-06, 1.45e-07, 4.15e-09),
    6: (0.0, 0.00741, -0.00155, 0.000267, -2.54e-05, 2.21e-06, -2.67e-07, 1.7e-08),
    7: (0.0, -0.00536, 0.000197, -3.28e-05, -1.36e-06, 1.91e-06, -4.06e-07, 4.19e-08),
    8: (0.0, 0.00157, -0.00149, 0.000262, -8.49e-05, 1.59e-05, -2.24e-06, 1.37e-07),
    9: (0.0, -0.00809, 0.000564, -0.000326, 7.59e-05, -9.18e-06, 5.63e-07, -1.18e-08),
    10: (0.0, -0.0363, 0.00208, 0.000251, -2.96e-05, 2.33e-06, -2.2e-07, 8.14e-09),
    11: (0.0, -0.0275, 0.0016, 0.000949, -0.000333, 5.92e-05, -5.44e-06, 2.06e-07),
    12: (0.0, -0.0102, 0.000226, -0.000151, 5e-05, -8.69e-06, 8.68e-07, -3.28e-08),
    13: (0.0, -0.00962, -1.91e-05, 1.57e-05, -3.19e-06, 4.16e-07, -3.72e-08, 2.12e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.058, None),  # 1
    (4.43, 1.6, 1.48),
    (85.664, 1.088, None),
    (8.627, 0.819, 1.53),
    (-24.809, 0.109, None),  # 5
    (-8.65, 0.503, 1.61),
    (4.256, 0.517, None),
    (7.547, 1.6, 1.67),
    (-22.121, 0.037, None),
    (5.421, 0.788, 1.61),  # 10
    (3.276, 2.994, None),
    (-17.791, 0.683, 1.53),
    (-30.272, 2.382, None),
    (INF, 0.21, 1.52),
    (INF, 0.35, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12216259B2/example-1100")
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
