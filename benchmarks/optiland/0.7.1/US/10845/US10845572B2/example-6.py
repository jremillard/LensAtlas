"""Camera lens, 6 elements, 18.45 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000225513, 5.62684e-06, -3.11498e-07, 2.96319e-08, -9.92939e-10, 1.49463e-11),
    10: (0.0, 0.000267595, -7.23834e-08, 0.0, 0.0, 0.0, 0.0),
    11: (8.02127, 0.000635106, 1.02195e-05, -9.60305e-08, 6.19345e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.798, 0.7, 1.58313),  # 1
    (12.11, 2.46, None),
    (-16.845, 0.6, 1.61293),
    (8.688, 2.98, 1.83481),
    (-20.339, 1.1, None),  # 5
    (INF, 1.21, None),
    (11.799, 2.94, 1.83481),
    (-8.814, 0.5, 1.6727),
    (11.699, 1.6, None),
    (-17.164, 1.0, 1.9027),  # 10
    (-18.04, 13.039, None),
    (INF, 1.4, 1.51633),
    (INF, 0.699907, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845572B2/example-6")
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
