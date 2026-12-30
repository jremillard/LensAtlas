"""Projection lens for a television tube, 104.3 mm, F/1.1. Optiland 0.7.1.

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
    2: (1.326, 1.04e-07, -1.25e-11, 3.98e-15, -3.54e-19),
    3: (0.01, -9.08e-08, -3.05e-11, 3.92e-15, -3.1e-18),
    6: (0.01, 2.23e-07, 9.48e-11, -4.75e-14, 8.94e-18),
    8: (0.0, 2.96e-07, 2.18e-10, -1.19e-13, 1.46e-17),
    9: (0.0, -3.54e-06, 2.81e-09, -1.67e-12, 4.07e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (319.058, 9.104, 1.491),  # 1
    (1175.302, 122.0, None),
    (63.931, 20.712, 1.491),
    (257.432, 0.2, None),
    (114.519, 12.406, 1.491),  # 5
    (-781.546, 27.255, None),
    (INF, 5.0, 1.491),
    (-609.533, 29.426, None),
    (-49.37, 2.0, 1.491),
    (INF, 5.558544, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-11")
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
