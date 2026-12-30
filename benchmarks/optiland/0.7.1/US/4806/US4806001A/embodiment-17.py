"""Endoscope objective, 7 elements, 1 mm, f/3.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-1.0, 0.051666, 0.1371),
    14: (-1.0, 0.17323, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.0105, 0.3592, 1.883),  # 1
    (0.8194, 0.7184, None),
    (9.2577, 0.3592, 1.53172),
    (-30.2947, 0.3879, None),
    (2.6624, 0.5029, 1.72825),  # 5
    (-3.7679, 0.1252, None),
    (INF, 0.274, None),
    (4.8937, 0.6552, 1.58913),
    (-0.8923, 0.2874, 1.80518),
    (-1.5847, 0.1901, None),  # 10
    (2.5445, 0.5029, 1.6583),
    (-34.1731, 0.3, None),
    (-1.3263, 0.2514, 1.80518),
    (-7.545, 0.3471, None),
    (INF, 0.7184, 1.54869),  # 15
    (INF, -0.09920753, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-17")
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
