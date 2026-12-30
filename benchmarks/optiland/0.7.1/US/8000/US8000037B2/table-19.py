"""Miniature camera lens, 5 elements, 2.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2142, -0.05725, -0.3994, 1.641, -3.582, -8.302, 33.39, -30.42, 9.615, 2.951),
    3: (-3903.0, -0.05336, -0.5659, 2.938, -10.8, -5.647, 54.91, 13.65, -30.19, -327.1),
    4: (-100.8, -0.58, 0.5138, -6.586, 6.694, 18.6, -26.39, -139.5, -78.3, -239.5),
    5: (-10000.0, 0.1142, -0.1173, 0.04579, 0.00447, -0.006843, -0.001616, 0.001154, 0.0001103, -6.423e-05),
    6: (-2.64, 0.1523, -0.01986, -0.004479, 0.0003572, 0.0003567, -3.223e-05, 0.0, 0.0, 0.0),
    9: (-10000000.0, 0.227, -0.3289, 0.1522, -0.01753, -0.004935, 0.0005359, 0.0002729, 2.907e-05, -1.991e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.952295954, 0.35, 1.48749),  # 1
    (-4.105889586, 0.348086, 1.5737),
    (25.8190492, 0.441, None),
    (-4.865878968, 1.249, 1.5737),
    (321.3645969, 0.223074, None),  # 5
    (-1.759377165, 0.05, 1.5737),
    (INF, 0.3, 1.48749),
    (INF, 0.13, 1.5737),
    (15.16181409, 0.078878, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000037B2/table-19")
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
