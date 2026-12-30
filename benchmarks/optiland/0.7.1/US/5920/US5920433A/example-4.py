"""Camera lens, 11 elements, 22.98 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.80344, 2.93679e-06, -8.25623e-10, 3.22479e-13, -3.01715e-17),
    18: (-33.5166, -4.13775e-06, -1.35342e-09, 1.94824e-13, -2.08866e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (106.54, 3.2, 1.49171),  # 1
    (25.268, 24.24, None),
    (31.382, 2.0, 1.51633),
    (22.388, 10.11, None),
    (-86.009, 2.0, 1.60311),  # 5
    (336.619, 5.25, None),
    (48.817, 6.43, 1.84666),
    (-999.799, 10.08, None),
    (-103.7, 5.51, 1.834),
    (-41.59, 9.99, None),  # 10
    (-26.867, 2.5, 1.84666),
    (47.4, 17.92, 1.6968),
    (-45.053, 0.21, None),
    (60.6, 15.62, 1.60311),
    (-270.988, 1.54, None),  # 15
    (137.314, 8.95, 1.60311),
    (-211.88, 13.67, None),
    (150.57, 9.05, 1.49171),
    (-56.877, 2.9, None),
    (-41.499, 2.5, 1.51633),  # 20
    (-68.599, 22.32084, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920433A/example-4")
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
