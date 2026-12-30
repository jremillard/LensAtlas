"""Camera lens, 11 elements, 100 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    5: (0.0, 0.003611, 4.878e-08, 3.087e-12, 2.204e-15),
    14: (0.0, -0.002901, 1.892e-07, 3.507e-11, -3.178e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (202.86, 12.38, 1.60311),  # 1
    (777.09, 0.19, None),
    (167.94, 12.38, 1.60311),
    (513.29, 0.19, None),
    (INF, 5.8, 1.49831),  # 5
    (60.33, 16.83, 1.7725),
    (223.73, 1.93, None),
    (345.74, 5.61, 1.53172),
    (46.63, 26.11, None),
    (INF, 18.96, None),  # 10
    (-44.54, 4.84, 1.84666),
    (513.02, 21.28, 1.883),
    (-59.36, 4.84, 1.68893),
    (INF, 0.29, None),
    (-767.37, 12.57, 1.804),  # 15
    (-111.18, 0.29, None),
    (2131.69, 14.89, 1.7725),
    (-112.98, 0.97, None),
    (134.61, 8.41, 1.60311),
    (967.11, 74.67178, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4717245A/numerical-example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
