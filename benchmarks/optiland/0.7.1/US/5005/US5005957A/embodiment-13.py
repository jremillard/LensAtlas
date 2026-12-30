"""Endoscope objective, 6 elements, 1 mm, f/5.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.17732, -0.005147),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2417, 1.769),  # 1
    (INF, 0.1208, None),
    (1.7634, 0.3021, 1.8061),
    (0.4713, 0.2417, None),
    (INF, 0.8472, 1.8061),  # 5
    (INF, 2.2948, 1.8061),
    (-1.5109, 0.1813, None),
    (4.3329, 1.1178, 1.60311),
    (-1.2674, 0.2417, 1.84666),
    (-1.8784, 0.3021, None),  # 10
    (-1.227, 0.3625, 1.84666),
    (-5.7567, 0.1631, None),
    (6.2536, 0.6586, 1.6516),
    (-3.4067, 1.429553, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-13")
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
