"""Eyepiece, 6 elements, 21.62 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-13.34598, -4.708608e-06, 1.306524e-07, 6.222581e-11, -1.615528e-12),
    6: (-414339.1, -2.340399e-05, 6.35461e-08, 2.807194e-10, -1.45533e-12),
    7: (548.5979, 4.669699e-05, 1.637019e-07, -2.126294e-09, 3.262974e-12),
    8: (-3.475104, 8.52946e-05, 4.682498e-08, -1.650631e-09, 2.153772e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, None),  # 1
    (-83.3874, 1.178085, 1.80518),
    (-101.5613, 4.911443, 1.83481),
    (-24.50339, 0.1973921, None),
    (-71.52993, 1.415256, 1.80518),  # 5
    (-1072.932, 0.1991061, None),
    (576.4792, 1.495441, 1.804),
    (-51.74215, 0.1961301, None),
    (30.16041, 16.39692, 1.88067),
    (-45.23118, 1.446452, 1.92286),  # 10
    (28.08398, 9.164111, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5926321A/table-3")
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
