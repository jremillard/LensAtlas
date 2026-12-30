"""Projection lens for a television tube, 185 mm, F/1.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -3.271e-08, 5.71e-14, -9.089e-17, 3.046e-21),
    4: (-5.183, 3.372e-08, -8.155e-14, -1.687e-16, 1.257e-20),
    5: (-5.599, -1.161e-06, 1.336e-10, -6.962e-15, -5.108e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (277.28, 16.32, 1.492),  # 1
    (INF, 165.0, None),
    (134.85, 34.21, 1.492),
    (-320.56, 119.16, None),
    (-71.29, 2.0, 1.492),  # 5
    (INF, 0.0, None),
    (INF, 19.5, 1.501),
    (INF, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-7")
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
