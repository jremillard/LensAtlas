"""Camera lens, 6 elements, 22.99 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.83484e-05, -2.17156e-07, 5.68288e-09, -1.59389e-10),
    10: (0.0, 5.68159e-05, 2.68561e-07, -3.11147e-10, 2.28609e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-19.075, 1.0, 1.68893),  # 1
    (47.506, 0.1, None),
    (18.926, 2.16, 1.883),
    (-23.061, 0.8, None),
    (INF, 4.79, None),  # 5
    (-8.544, 0.82, 1.69895),
    (28.214, 2.56, 1.83481),
    (-20.938, 0.1, None),
    (-138.07, 2.76, 1.7432),
    (-12.915, 8.72, None),  # 10
    (-11.296, 1.2, 1.51742),
    (-22.532, 7.379, None),
    (INF, 1.3, 1.5168),
    (INF, 0.499919, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9086525B2/embodiment-1")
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
