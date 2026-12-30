"""Wide endoscope objective F/2.617 with an aspheric surface in front. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0086037, -0.00038814, -2.7509e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.8295, 0.8048, 1.883),  # 1
    (18.1087, 0.1006, None),
    (6.3299, 0.6036, 1.8061),
    (2.4397, 0.9054, None),
    (9.6935, 0.4024, 1.883),  # 5
    (1.828, 2.4161, None),
    (50.2371, 0.5505, 1.7859),
    (24.9036, 0.5712, None),
    (-1.9359, 1.1101, 1.8061),
    (-2.2035, 0.3521, None),  # 10
    (INF, 0.0604, None),
    (-7.003, 1.3078, 1.58913),
    (-1.3038, 1.2575, 1.66998),
    (-4.5795, 1.6278, None),
    (43.0694, 1.1569, 1.8061),  # 15
    (-5.2656, 0.1509, None),
    (4.2797, 1.9115, 1.60311),
    (-4.2797, 0.6036, 1.80518),
    (7.1117, 2.507, None),
    (INF, 0.7042, 1.56384),  # 20
    (INF, 0.1032126, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-9")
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
