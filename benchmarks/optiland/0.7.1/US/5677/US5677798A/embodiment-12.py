"""Reproduction lens, 3 elements, 25.07 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.567  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.2519, -0.00070524, 0.00013585, -1.6325e-05, 0.0),
    5: (0.0, -0.001717, 6.7683e-05, -2.7572e-06, -3.3622e-08),
    6: (0.0, -0.00095818, 1.1319e-05, -1.4413e-07, -6.0723e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.611, 4.26, 1.59021),  # 1
    (6.316, 0.1, 1.52425),
    (6.316, 1.74, None),
    (INF, 2.74, None),
    (-682.456, 3.17, 1.58761),  # 5
    (-155.411, 14.4067, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677798A/embodiment-12")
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
