"""Projection television lens corrected for color, with 5 lenses, f = 122.2 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.01, 1.28e-07, 3.6e-12, -3.84e-17, -7.1e-21, -2.34e-23, 8.53e-27),
    4: (0.01, 2.07e-07, 1.86e-11, -6.34e-16, 4.54e-19, -1.23e-22, 1.31e-26),
    9: (1.0, -1.71e-06, 1.09e-09, -5.41e-13, 7.11e-17, 4.66e-20, -1.4e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-257.878, 8.0, 1.491),  # 1
    (-331.047, 81.171, None),
    (92.782, 22.0, 1.491),
    (25709.727, 0.2, None),
    (188.812, 5.644, 1.717),  # 5
    (89.913, 0.25, None),
    (89.284, 31.9, 1.517),
    (-176.24, 75.781, None),
    (-60.166, 2.352, 1.491),
    (INF, 11.94339, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-6")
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
