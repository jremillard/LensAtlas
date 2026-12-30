"""Projection lens, 4 elements, 35 mm, f/4.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 5.691e-06, 8.0233e-08),
    7: (0.0, -3.0181e-06, 0.0),
    8: (-1.0, -3.5265e-07, -1.773e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.048, 4.29, 1.49176),  # 1
    (18.582, 5.53, None),
    (INF, 6.97, None),
    (116.489, 5.52, 1.58913),
    (-31.562, 1.15, 1.78472),  # 5
    (-105.905, 17.19, None),
    (87.955, 1.91, 1.49176),
    (-17.898, 10.57552, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600488A/embodiment-8")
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
