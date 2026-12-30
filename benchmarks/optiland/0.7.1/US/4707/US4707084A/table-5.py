"""Projection lens for a television tube, 73.25 mm, F/1.12. Optiland 0.7.1.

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
    1: (0.01, -6.55e-07, 9.37e-11, -7.33e-14, 1.6e-17),
    4: (0.01, 7.93e-07, 4.06e-10, -2.04e-13, 9.84e-17),
    6: (0.01, 3.88e-07, 2.63e-10, -6.13e-13, 2.64e-16),
    7: (0.01, -1.6e-06, -8.42e-10, 2.71e-12, -1.33e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (129.775, 8.949, 1.491),  # 1
    (250.97, 31.809, None),
    (53.002, 20.26, 1.491),
    (-230.155, 16.007, None),
    (2920.596, 9.771, 1.491),  # 5
    (-80.811, 26.206, None),
    (-33.389, 2.0, 1.491),
    (-600.0, 6.440781, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-5")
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
