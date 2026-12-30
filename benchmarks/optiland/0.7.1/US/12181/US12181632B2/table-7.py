"""Miniature camera lens, 5 elements, 3.05 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 0.697393, -4.04942, 12.1039, -14.8109),
    2: (-0.446, -2.44974, 13.2387, -52.6907, 88.0575),
    3: (-0.849, 0.150537, -0.316171, -0.194175, 0.567611),
    4: (-1.0, -0.0155, 0.150869, -0.0971847, 0.0292929),
    5: (1.0, -0.038353, 0.0175608, 0.00733551, -0.000955173),
    6: (-0.775, -0.0509376, 0.00719078, 0.000225883, -0.000149326),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.258, 0.087, 1.5),  # 1
    (0.605, 1.616, 1.69),
    (-0.647, 0.157, 1.5),
    (-3.195, 0.844, None),
    (-2.53, 0.3, 1.51),  # 5
    (3.501, 0.346, None),
    (INF, 0.05, 1.47),
    (INF, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12181632B2/table-7")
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
