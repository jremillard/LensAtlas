"""Camera lens, 11 elements, 46.29 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    16: (0.0, 2.4524044e-06, -9.9118837e-07, 7.4450054e-08, 1.0574635e-09, -3.2438613e-10, 8.3777086e-12, 2.7473344e-13, -1.3957315e-14, 3.1206469e-16),
    17: (0.0, 1.0113984e-05, -1.3512634e-06, 1.5965913e-07, -6.1463324e-09, -4.2772151e-10, 5.3409441e-11, -1.03875e-12, -7.7119498e-14, 3.0352213e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (423.39447, 1.7, 1.56732),  # 1
    (24.46063, 5.72, None),
    (101.7505, 1.5, 1.497),
    (33.86324, 1.93, None),
    (36.10614, 4.26, 1.83481),  # 5
    (99.34008, 6.97, None),
    (26.32312, 8.0, 1.6516),
    (-105.36687, 2.84, None),
    (-93.85093, 8.15, 1.497),
    (-15.765, 1.01, 1.51742),  # 10
    (-120.39419, 4.59, None),
    (INF, 9.1, None),
    (-14.26229, 1.1, 1.69895),
    (282.14, 6.13, 1.497),
    (-23.27116, 0.15, None),  # 15
    (120.59544, 8.7, 1.854),
    (-30.25035, 2.3, None),
    (-42.34552, 3.27, 1.85478),
    (-32.27, 1.51, 1.62588),
    (-438.25596, 25.0, None),  # 20
    (INF, 3.2, 1.5168),
    (INF, 4.078, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10591702B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
