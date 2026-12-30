"""Projection lens for a television tube, 102.6 mm, F/1.13. Optiland 0.7.1.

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
    2: (1.326, 1.31e-07, -1.47e-11, 3.6e-15, -1.49e-19),
    3: (0.01, -8.61e-08, -3.41e-11, 6.93e-15, -4.18e-18),
    6: (0.01, 4.01e-07, 9.31e-11, -5.68e-14, 1.2e-17),
    7: (0.01, -3.62e-06, 3.01e-09, -1.23e-12, 1.02e-16),
    8: (0.01, -5.35e-07, 6.69e-10, -2.22e-13, 3.59e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (387.282, 9.105, 1.491),  # 1
    (3076.051, 122.0, None),
    (63.686, 22.346, 1.491),
    (308.432, 3.702, None),
    (117.49, 13.067, 1.491),  # 5
    (-421.744, 56.049, None),
    (-45.332, 2.0, 1.491),
    (-725.992, 4.647977, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-5")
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
