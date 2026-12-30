"""Projection lens, 4 elements, 175.12 mm, f/1.36. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.383e-08, 5.03442e-12, -4.2233e-16, -8.86129e-21),
    6: (21.7388, 6.13605e-08, -4.65162e-13, 2.59334e-16, -1.85397e-21),
    7: (-0.000656108, -1.7793e-07, 4.72538e-11, 2.80098e-16, -1.73093e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.49305),  # 1
    (INF, 153.0, None),
    (169.696, 32.0, 1.51841),
    (-319.839, 0.5, None),
    (1357.277, 8.0, 1.49305),  # 5
    (-785.255, 175.0, None),
    (-84.141, 4.0, 1.5871),
    (-91.5, 10.21, 1.4058),
    (INF, 10.0, 1.54),
    (INF, -0.04466422, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889417A/embodiment-2")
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
