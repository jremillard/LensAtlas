"""Projection lens for a television tube, 84.3 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.012e-07, -2.904e-11, -4.217e-13, -1.305e-16, 1.782e-20, 2.575e-23),
    2: (0.0, 2.45e-07, 3.88e-10, -6.627e-13, -9.977e-17, 8.908e-20, 1.446e-23),
    5: (0.01, 5.275e-07, 1.558e-09, -6.502e-14, -2.145e-16, -1.005e-19, 3.51e-23),
    6: (0.0, 1.726e-06, 1.716e-09, 1.073e-13, -8.155e-17, -6.784e-20, 8.617e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.231, 9.0, 1.492),  # 1
    (82.012, 22.198, None),
    (69.47, 25.0, 1.517),
    (-119.732, 13.51, None),
    (-106.983, 8.0, 1.492),  # 5
    (-82.691, 33.514, None),
    (-43.339, 5.0, 1.527),
    (-49.7, 5.0, 1.412),
    (INF, 12.5, 1.527),
    (-350.0, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4776681A/table-5")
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
