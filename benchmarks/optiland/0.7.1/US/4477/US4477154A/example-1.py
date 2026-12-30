"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, -0.00299, -5.7e-05, -3.65e-06, 1.829e-06, -1.597e-07, -1.088e-08, 2.147e-09, -1.075e-10, 1.752e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.75, 8.51, 1.6779),  # 1
    (101.73, 2.72, None),
    (-117.24, 2.9, 1.84666),
    (80.06, 4.4, None),
    (-84.22, 3.71, 1.5927),  # 5
    (-54.55, 0.53, None),
    (78.83, 5.14, 1.5927),
    (-157.09, 22.13, None),
    (-19.05, 3.48, 1.49171),
    (-28.92, 42.18723, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4477154A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
