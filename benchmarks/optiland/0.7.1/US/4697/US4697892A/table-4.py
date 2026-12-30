"""Projection lens for a television tube, 102.8 mm, F/1. Optiland 0.7.1.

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
    2: (1.326, 1.14e-07, -1.97e-11, 4.96e-15, -4.21e-19),
    4: (-0.01, 3.8e-07, 1.21e-10, -2.12e-14, 2.73e-18),
    5: (-0.01, -6e-10, -1.92e-11, 1.22e-14, -5.87e-18),
    7: (-0.01, -4.27e-06, 2.14e-09, -4.57e-13, 6.09e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.1, 1.491),  # 1
    (-491.74, 122.0, None),
    (68.16, 26.04, 1.491),
    (267.01, 5.88, None),
    (126.4, 18.0, 1.491),  # 5
    (-242.22, 58.04, None),
    (-51.21, 2.0, 1.491),
    (INF, 1.963674, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-4")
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
