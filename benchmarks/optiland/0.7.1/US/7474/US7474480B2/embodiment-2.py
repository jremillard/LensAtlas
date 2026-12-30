"""Miniature camera lens, 4 elements, 2.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.02994, 0.006405, 0.0),
    4: (0.0, 0.056828, 0.047154, 1.08844),
    5: (0.0, -0.21431, 0.281122, -0.78924),
    8: (0.0, 0.132772, -0.11354, -0.07192),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.041, 0.1284, 1.5901),  # 1
    (INF, 0.5, 1.474),
    (INF, 0.13, 1.4431),
    (1.2688, 0.347, None),
    (1.9059, 0.13, 1.5148),  # 5
    (INF, 0.5, 1.474),
    (INF, 0.1364, 1.5901),
    (-12.3649, 0.7, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474480B2/embodiment-2")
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
