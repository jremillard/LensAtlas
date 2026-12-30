"""Viewfinder for a compact camera, 5 parts, magnification 0.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.001192, -4.152e-05, 0.0),
    4: (0.0, -0.0009795, 7.087e-06, 0.0),
    5: (0.0, 0.001654, -3.645e-05, 4.06958e-06),
    10: (0.0, -9.653e-05, -9.117e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.72, 1.2, 1.58306),  # 1
    (5.48, 4.07, None),
    (INF, 4.0, None),
    (15.78, 3.6, 1.49171),
    (-4.514, 2.4, None),  # 5
    (INF, 14.0, 1.5709),
    (-16.0, 2.0, None),
    (INF, 25.0, 1.5709),
    (INF, 0.2, None),
    (27.63, 2.5, 1.49171),  # 10
    (-14.37, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6052541A/example-1")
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
out["f2_over_f1"] = None  # this program cannot calculate it
out["D_over_f1"] = None  # this program cannot calculate it
out["fe_over_R7"] = None  # this program cannot calculate it
print(json.dumps(out))
