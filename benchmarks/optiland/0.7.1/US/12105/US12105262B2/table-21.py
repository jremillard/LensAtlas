"""Camera lens, 5 elements, 16.7472 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.009, -0.0005965, -8.283e-06, -1.062e-07, -4.229e-09, -1.604e-11),
    2: (0.326, -0.0006704, -1.192e-05, -9.022e-08, -1.699e-08, 3.355e-10),
    9: (34.0, -0.0005136, -1.8e-05, 1.145e-06, -8.131e-08, 2.155e-09),
    10: (71.0, -0.000599, -1.025e-05, 5.818e-07, -2.772e-08, 4.048e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.5151, 2.0, 1.59),  # 1
    (6.6702, 1.4674, None),
    (INF, 6.814, None),
    (37.1953, 3.39, 1.62),
    (-14.2103, 0.1, None),  # 5
    (9.53, 3.27, 1.62),
    (-60.0, 3.611, 1.73),
    (7.311, 2.4898, None),
    (55.34, 4.412, 1.69),
    (39.0493, 0.9335, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 1.9287, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-21")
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
