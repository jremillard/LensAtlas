"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    4: (0.084519, 6.63372e-07, -3.7400000000000004e-08, 3.3100100000000002e-09, -5.77508e-11, 7.5938e-13, -6.16511e-14, -2.84727e-16),
    8: (-0.91385, -1.2589800000000001e-05, 1.8780499999999998e-07, -4.5985199999999995e-08, -2.99232e-10, 1.2010099999999999e-10, 4.5732e-14, -3.19917e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.015, 9.47, 1.6968),  # 1
    (56.991, 3.53, None),
    (-121.48, 2.35, 1.567),
    (27.786, 3.59, None),
    (37.352, 7.35, 1.492),  # 5
    (-57.592, 21.61, None),
    (-16.695, 5.44, 1.567),
    (-20.454, 51.022448, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4688903A/embodiment-19")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
