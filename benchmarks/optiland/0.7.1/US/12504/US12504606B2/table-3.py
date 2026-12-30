"""Telephoto lens, 5 elements, 30.9 mm, f/4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.32294, 0.0001994264, 9.286518e-06, 6.398143e-07, -2.944503e-08, 3.597162e-09, -1.152636e-10),
    2: (0.0, 0.0005995384, 6.859981e-06, -8.969488e-07, 2.089469e-08, -7.893727e-10, 0.0),
    4: (0.0, -0.0001716042, -2.291262e-06, -6.444615e-07, 3.968568e-07, 0.0, 0.0),
    5: (-0.05493, -0.0004182969, 1.154593e-05, -1.078649e-05, 9.431159e-07, -1.446364e-08, 0.0),
    7: (-4.64603, -0.0007435703, -2.272012e-05, 1.108718e-05, -5.754344e-07, -6.978795e-08, 5.652417e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.388, 2.3, 1.5348),  # 1
    (-12.916, 0.05, None),
    (-16.737, 1.33, 1.61444),
    (8.254, 1.567, None),
    (8.605, 1.522, 1.65037),  # 5
    (-8.592, 0.05, None),
    (-12.452, 0.767, 1.63492),
    (8.497, 0.23, None),
    (51.891, 0.8, 1.5441),
    (10.245, 17.0, None),  # 10
    (INF, 0.11, 1.5168),
    (INF, 0.59, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12504606B2/table-3")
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
