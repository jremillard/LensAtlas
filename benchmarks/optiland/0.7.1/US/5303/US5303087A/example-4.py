"""Camera lens, 7 elements, 94.4 mm, f/4.6. Optiland 0.7.1.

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
    1: (0.0, 9.549e-07, -2.138e-10, 2.87e-14, 7.951e-18),
    7: (0.0, 2.375e-07, -3.144e-10, -4.585e-11, 1.248e-13),
    8: (0.0, 3.988e-07, -3.102e-09, -2.801e-11, 9.074e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (406.18, 4.0, 1.49375),  # 1
    (2292.66, 0.2, None),
    (170.63, 4.0, 1.77621),
    (39.16, 15.59, None),
    (102.2, 6.7, 1.85501),  # 5
    (352.35, 44.14, None),
    (-1322.39, 3.0, 1.49375),
    (-456.88, 36.53, None),
    (-86.71, 5.0, 1.81265),
    (794.36, 0.99, None),  # 10
    (-497.15, 5.53, 1.69979),
    (-66.25, 0.2, None),
    (394.22, 6.33, 1.69979),
    (-99.92, 182.000443, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303087A/example-4")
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
