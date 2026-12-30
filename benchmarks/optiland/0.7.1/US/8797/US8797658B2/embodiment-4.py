"""Miniature camera lens, 3 elements, 2.74 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6412, -0.19489, 0.78253, -6.6972, 17.27, -19.055, 0.0),
    2: (3.6135, -0.16664, -0.67346, 3.0892, -8.8087, 8.9644, 0.0),
    4: (-0.80429, -0.051937, 0.56069, -1.1462, 3.6535, -11.143, 15.263),
    5: (15.144, -0.39382, 1.1392, -1.0642, 0.61384, -0.37815, 0.23648),
    6: (-3.3236, -0.21523, 0.18397, -0.074942, 0.01112, 0.00090852, -0.00034382),
    7: (-1.7129, -0.31534, 0.20775, -0.077168, 0.013616, -0.00081778, -6.4318e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.963, 0.524, 1.544),  # 1
    (-2.181, -0.08, None),
    (INF, 0.43, None),
    (-1.174, 0.734, 1.607),
    (-5.858, 0.32, None),  # 5
    (0.834, 0.524, 1.544),
    (0.975, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 0.455, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797658B2/embodiment-4")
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
