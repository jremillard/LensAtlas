"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 2.543e-06, 9.373e-10, -9.2378e-13, 1.6121e-15, 6.0762e-20),
    9: (0.0, 6.9359e-07, -1.3212e-09, 1.1398e-11, -2.0679e-14, 1.8494e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (42.248, 10.92, 1.60311),  # 1
    (101.7, 3.6, None),
    (-1997.761, 5.0, 1.4914),
    (4028.034, 4.67, None),
    (-148.661, 4.85, 1.84666),  # 5
    (121.642, 6.69, None),
    (86.47, 12.01, 1.7885),
    (-77.803, 32.87, None),
    (-28.629, 6.77, 1.4914),
    (-73.346, 27.884, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-13")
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
