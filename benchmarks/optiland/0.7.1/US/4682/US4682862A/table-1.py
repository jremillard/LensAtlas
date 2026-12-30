"""Projection lens for a television tube, 67.91 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -1.306e-06, -1.032e-09, 4.428e-13, -5.432e-16, 4.663e-19, -1.984e-22),
    3: (0.01, 2.57e-08, -1.528e-10, 1.22e-14, -3.139e-16, -4.321e-20, 2.879e-22),
    4: (0.01, 5.337e-07, -2.943e-10, 5.879e-13, -5.148e-16, 7.578e-20, 2.282e-22),
    7: (0.01, -8.391e-06, 2.263e-08, -2.779e-11, 1.374e-14, 2.312e-18, -1.497e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (83.645, 6.2, 1.492),  # 1
    (313.189, 21.698, None),
    (-95.418, 6.0, 1.492),
    (-85.851, 0.5, None),
    (94.246, 22.5, 1.517),  # 5
    (-66.661, 44.437, None),
    (-34.347, 2.0, 1.492),
    (INF, 2.202127, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682862A/table-1")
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
