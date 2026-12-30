"""Projection lens for a television tube, 72.881 mm, F/1.12. Optiland 0.7.1.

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
    2: (0.0, 4.86e-07, -5.81e-12, 7.65e-14, -8.09e-19),
    3: (-1.0, -1.3e-07, -1.55e-10, -3.63e-14, -1.13e-17),
    5: (0.01, -3.21e-08, -2.68e-10, 4.07e-13, -1.23e-16),
    7: (0.01, -5.64e-06, 2.45e-09, -3.7e-12, 4.55e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (185.971, 8.949, 1.491),  # 1
    (115.96, 28.666, None),
    (53.594, 21.61, 1.491),
    (-198.472, 18.107, None),
    (180.049, 14.058, 1.491),  # 5
    (-89.499, 30.417, None),
    (-38.732, 2.0, 1.491),
    (INF, 9.122694, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-7")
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
