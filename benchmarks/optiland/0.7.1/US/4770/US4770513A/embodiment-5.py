"""Projection lens for a television tube, 143.7 mm, F/1.2. Optiland 0.7.1.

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
DISTANCE = 1720.4  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.274e-07, -6.692e-12, -6.573e-16, 5.935e-20),
    10: (0.0, 3.193e-07, -1.445e-10, 8.974e-14, -2.059e-17),
    11: (-1.0, -4.082e-09, -5.188e-10, 2.504e-13, -5.752e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (113.095, 20.0, 1.62287),  # 1
    (797.471, 0.9, None),
    (167.032, 16.0, 1.49311),
    (INF, 6.0, 1.58975),
    (110.177, 71.0, None),  # 5
    (121.636, 22.0, 1.62287),
    (-93.688, 5.0, 1.6241),
    (-280.383, 17.0, None),
    (132.241, 8.0, 1.49311),
    (109.869, 40.1, None),  # 10
    (-67.597, 7.0, 1.49311),
    (INF, 0.0, None),
    (INF, 9.0, 1.41),
    (INF, 11.3, 1.51872),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770513A/embodiment-5")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
