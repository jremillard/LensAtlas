"""Binocular magnifier for a small bright screen, 4 elements, f 32 mm. Optiland 0.7.1.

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
    3: (-1.0, -3.075859e-06, -2.39331e-09, 5.0879675e-12, -2.3529152e-15),
    8: (-1.0, 1.6200846e-06, 4.4770853e-09, -8.5488883e-12, 5.5044338e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-494.0, 9.6, 1.713),  # 1
    (-53.8, 0.1, None),
    (50.8, 15.0, 1.713),
    (-112.2, 7.8, None),
    (-75.5, 10.0, 1.713),  # 5
    (-50.1, 3.9, None),
    (-99.3, 8.8, 1.713),
    (-48.0, 40.0, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3936152A/example-3")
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
