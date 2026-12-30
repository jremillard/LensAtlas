"""Telephoto lens, 12 elements, 295.3 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    16: (0.0, -5.5841e-07, -1.9718e-10),
    17: (0.0, -7.0834e-07, -1.1493e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (146.791, 16.0, 1.4952),  # 1
    (-627.872, 0.4, None),
    (131.088, 14.0, 1.4952),
    (-624.766, 2.0, None),
    (-557.094, 3.5, 1.74),  # 5
    (308.127, 78.0, None),
    (-89.99, 1.7, 1.66608),
    (-245.002, 3.365, None),
    (625.958, 5.5, 1.5168),
    (-117.962, 6.0, None),  # 10
    (-2511.111, 5.5, 1.70055),
    (-69.899, 1.5, 1.58913),
    (377.175, 3.0, None),
    (-264.704, 3.34, 1.66998),
    (-100.0, 1.894, 1.6779),  # 15
    (65.865, 3.0, None),
    (100.769, 1.5, 1.4914),
    (99.255, 10.252, None),
    (INF, 1.6, None),
    (370.033, 1.6, 1.64769),  # 20
    (78.943, 6.0, 1.60311),
    (-89.239, 93.64672, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973836A/embodiment-3")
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
