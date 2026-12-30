"""Wide-angle lens, 6 elements, 2.88 mm, f/1.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (0.0, -0.0068, 0.002866, 7.73e-05, 7.123e-06, 6.031e-07, 2.634e-08),
    2: (0.0, 0.001055, -0.001805, -2.578e-05, 2.924e-05, 1.28e-06, -5.736e-07),
    3: (-12.648, -0.003775, -0.005179, -0.001526, -0.0003977, -3.727e-05, 2.297e-05),
    5: (-1.584, -0.002705, -0.001024, -0.000138, 4.881e-06, 1.706e-05, 1.073e-05),
    6: (0.0, 6.71e-06, -5.063e-05, 8.607e-06, 1.04e-05, 2.369e-06, -1.259e-06),
    7: (0.0, -0.007865, -0.004201, -0.0005913, -6.098e-05, -7.227e-06, -2.02e-06),
    8: (0.0, 1.689e-05, -0.0001348, 0.0001128, 1.191e-06, -1.15e-05, 2.256e-06),
    9: (0.0, -2.033e-05, 0.0003278, -7.891e-05, -2.396e-05, -4.442e-07, 1.758e-06),
    10: (0.661, -0.16, -0.037, 0.007012, 4.418e-05, -0.0001821, 3.993e-06),
    11: (0.0001, 9.563e-05, 5.88e-05, 5.524e-05, 4.167e-06, -4.528e-09, -1.678e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.488, 0.22, 1.59),  # 1
    (4.433, 1.527, None),
    (5.01, 2.09, 1.53),
    (INF, 2.1, 1.53),
    (-3.76, 0.042, None),  # 5
    (6.892, 1.0, 1.53),
    (-15.705, 0.024, None),
    (8.549, 1.047, 1.53),
    (-7.953, 1.241, None),
    (-3.915, 0.16, 1.59),  # 10
    (-80.0, 0.339, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12699255B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
