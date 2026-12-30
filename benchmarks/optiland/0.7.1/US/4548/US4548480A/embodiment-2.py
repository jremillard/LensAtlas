"""Projection television lens 116.89 mm f/1.07 with three lenses. Optiland 0.7.1.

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
    1: (0.0, -1.6326e-07, -1.3586e-11, -7.7066e-15, 1.3647e-18),
    2: (0.0, -5.4613e-08, 1.4308e-11, -5.8274e-15, 9.3074e-19),
    5: (0.0, -3.7667e-07, 2.2573e-10, 8.3169e-14, 1.7814e-17),
    6: (0.0, -1.113e-07, -4.0357e-11, 2.337e-14, -3.462e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (97.656, 19.39, 1.491),  # 1
    (-4804.913, 86.02, None),
    (115.067, 14.39, 1.589),
    (-273.293, 49.15, None),
    (-55.849, 4.0, 1.491),  # 5
    (507.712, -2.260721, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4548480A/embodiment-2")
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
