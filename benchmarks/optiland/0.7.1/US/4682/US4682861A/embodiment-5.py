"""Projection lens for a television tube, 100 mm, F/1.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.000312, 0.0, -2.3e-07, 0.0, -6.19e-11, 0.0, 3.24e-15, 0.0, -2.69e-18),
    6: (0.0, 0.0, -7.39e-07, 5.61e-07, -1.94e-11, -3.94e-10, -1.31e-12, 2.27e-13, -1.18e-16, -5.45e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (136.47, 9.76, 1.49375),  # 1
    (599.41, 59.89, None),
    (-30105.01, 19.61, 1.60542),
    (-103.24, 0.15, None),
    (73.72, 26.18, 1.49375),  # 5
    (106.11, 51.29, None),
    (-55.75, 5.02, 1.51825),
    (INF, 0.2, None),
    (INF, 6.12, 1.442),
    (INF, 10.94, 1.54212),  # 10
    (5017.5, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682861A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
