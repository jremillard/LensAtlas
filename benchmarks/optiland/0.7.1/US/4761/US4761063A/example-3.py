"""Projection television lens, 5 lenses, F/1, f = 86.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.006, -9.464e-07, 8.1e-10, -2.905e-13, 7.635e-18),
    2: (0.0, 2.212e-06, -3.631e-10, -1.13e-13, 7.683e-18),
    3: (0.0, 3.87e-06, -3.185e-09, 8.07e-13, -6.082e-17),
    4: (0.0, 1.382e-06, -2.376e-09, 7.996e-13, -8.13e-17),
    7: (0.0, -1.249e-08, -1.552e-09, 1.025e-12, -9.037e-16),
    8: (0.0, 5.111e-07, -1.346e-09, 7.013e-13, -6.797e-16),
    9: (-1.0, 6.202e-07, -3.808e-09, 3.019e-12, -1.197e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (129.014, 11.0, 1.492),  # 1
    (-185.983, 6.286, None),
    (312.244, 3.0, 1.596),
    (91.275, 27.423, None),
    (72.22, 21.271, 1.519),  # 5
    (-179.623, 21.411, None),
    (343.591, 6.609, 1.492),
    (-313.07, 37.0, None),
    (-31.873, 4.0, 1.491),
    (-48.0, 5.0, 1.438),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4761063A/example-3")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
