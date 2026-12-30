"""Projection lens for a television tube, 104.3 mm, F/1. Optiland 0.7.1.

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
    2: (1.326, 1e-07, -1.45e-11, 4.06e-15, -3.35e-19),
    3: (0.01, -1.59e-07, -2e-11, 3.27e-15, -2.58e-18),
    6: (0.01, 2.82e-07, 1.22e-10, -5.38e-14, 1.11e-17),
    7: (0.01, -7.52e-06, 4.8e-09, -1.82e-12, 1.66e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (403.31, 9.1, 1.491),  # 1
    (3045.2, 122.0, None),
    (66.9, 22.32, 1.491),
    (431.31, 10.22, None),
    (132.76, 12.7, 1.491),  # 5
    (-469.26, 60.0, None),
    (-65.01, 2.0, 1.491),
    (INF, 1.389114, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-2")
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
