"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.0096277),
    13: (0.0, -0.032235),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.8227, 0.6155, 1.883),  # 1
    (1.7026, 1.0434, None),
    (2.3876, 0.4505, 1.788),
    (0.9653, 0.8366, None),
    (INF, 0.1222, None),  # 5
    (-7.1626, 1.166, 1.58913),
    (-1.5456, 0.6796, None),
    (-5.629, 1.1942, 1.58913),
    (-2.7189, 0.1287, None),
    (3.5875, 2.0335, 1.618),  # 10
    (-2.1429, 0.352, 1.84666),
    (20.9041, 0.5519, None),
    (2.1991, 2.2863, 1.49109),
    (INF, -0.050803, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867546A/embodiment-10")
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
