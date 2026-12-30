"""Projection lens for a television tube, 73.46 mm, F/1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.367e-07, -7.618e-10, 1.948e-13, -9.533e-18, -1.828e-19, -1.243e-22),
    2: (0.0, 8.323e-07, 1.028e-10, 2.659e-13, 2.195e-16, -1.797e-19, -7.675e-24),
    3: (-1.0, -5.358e-07, 2.188e-10, 6.487e-14, -1.189e-17, -8.486e-21, 1.435e-23),
    4: (-1.0, -5.07e-07, -7.779e-11, -1.567e-13, 4.046e-19, 4.275e-20, 4.21e-24),
    5: (0.01, -6.246e-06, 6.94e-09, -9.249e-12, 4.418e-15, -1.729e-19, -4.298e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.476, 9.0, 1.491),  # 1
    (117.72, 16.64, None),
    (95.471, 26.0, 1.491),
    (-61.646, 35.75, None),
    (-40.48, 2.0, 1.586),  # 5
    (-45.194, 8.2, 1.46),
    (INF, 15.5, 1.526),
    (-600.001, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4685774A/table-8")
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
