"""Dot projector lens, 3 lenses, 4.5914 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 6  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.5719, 0.8136, -0.34019, -7.3706, 54.145, -177.52, 291.73, -201.23),
    2: (20.134, -0.42185, 3.8325, -29.554, 129.98, -339.5, 452.61, -242.87),
    3: (-21.521, -6.1162, 64.612, -971.28, 11669.0, -95547.0, 408290.0, -578780.0),
    4: (2.0396, 0.069299, 12.612, -293.16, 5492.4, -59735.0, 335420.0, -753710.0),
    5: (-8.596, -0.072655, 0.034101, -0.054827, 1.4854, -5.8489, 10.452, -6.283),
    6: (-0.28242, -0.010843, -0.1324, 1.03, -4.6655, 11.432, -14.442, 7.5454),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.771302, 0.52, 1.6337),  # 1
    (3.307817, 0.681, None),
    (-0.82704, 0.18, 1.7399),
    (1.107733, 0.765, None),
    (-2.66174, 0.554, 1.7399),  # 5
    (-0.91684, 399.64, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996447B2/embodiment-1")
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
