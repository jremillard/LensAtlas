"""Camera lens, 5 elements, 17.7437 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.88  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.77, -0.000668, -1.379e-05, -1.398e-07, 1.978e-09, -2.577e-10),
    2: (0.183, -0.0008815, -2.417e-05, -2.973e-07, -1.952e-09, -4.688e-10),
    9: (74.0, -0.0003081, -3.108e-05, 3.371e-06, -2.901e-07, 4.934e-09),
    10: (81.0, -0.0006605, 5.536e-07, -2.451e-07, -8.397e-10, 1.329e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.8543, 2.3477, 1.53),  # 1
    (5.9486, 1.8768, None),
    (INF, 4.3284, None),
    (40.3726, 2.9876, 1.62),
    (-12.8365, 0.1, None),  # 5
    (9.3882, 3.9289, 1.59),
    (-34.6819, 3.5539, 1.74),
    (6.4194, 2.3106, None),
    (93.1278, 4.9932, 1.69),
    (-71.3614, 0.5759, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 1.6321, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-25")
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
