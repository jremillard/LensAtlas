"""Projection lens, 6 elements, 7.9 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, -0.0054337, 0.0056526, -0.00097086, -0.00047799, 0.00010731, 5.2504e-05, -1.0431e-05, -3.5676e-06, 3.0675e-07, 2.0881e-07, 1.0748e-08, -1.4097e-08, 1.3345e-09, 0.0, 0.0, -3.707e-27, -4.6588e-29, -4.6588e-31),
    2: (-1.0, -0.0014025, -0.0047886, 0.01564, -0.011623, 0.0031116, 0.00026686, -0.00020116, -3.4798e-05, 1.5997e-05, 2.7001e-06, -1.3161e-06, 1.105e-07, 0.0, 0.0, -6.0386e-25, -4.6588e-27, -4.6588e-29, -4.6588e-31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.618, 0.75, 1.8035),  # 1
    (3.941, 3.03, None),
    (-172.649, 2.081, 1.8467),
    (-11.937, 2.234, None),
    (INF, 3.669, None),  # 5
    (-11.097, 1.742, 1.8),
    (-7.338, 3.003, None),
    (-149.682, 0.75, 1.8467),
    (8.873, 3.674, 1.497),
    (-12.026, 4.889, None),  # 10
    (17.335, 3.808, 1.713),
    (-46.158, 0.994, None),
    (INF, 13.6, 1.5163),
    (INF, 0.01445612, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-14")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
