"""Miniature camera lens, 3 elements, 4.501 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.58907, -0.089297, -0.137341, 0.138807, -0.534763),
    3: (-4.01601, -0.257713, 0.154343, -0.33349, 0.203944),
    4: (-3.50642, -0.556975, 0.943454, -1.28937, 0.748294),
    5: (-1.92013, -0.0666755, 0.129249, -0.0604606, 0.0121338),
    6: (-4.99574, -0.0190402, 0.00399856, -3.29057e-05, -6.85647e-05),
    7: (-0.78917, -0.032342, -0.00193826, 0.00112646, -0.000116186),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (1.985, 1.25, 1.58913),
    (-1.609, 0.23, None),
    (-0.867, 1.0, 1.81474),
    (-5.485, 0.48, None),  # 5
    (1.496, 1.4, 1.49171),
    (3.07, 1.54, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-14")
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
