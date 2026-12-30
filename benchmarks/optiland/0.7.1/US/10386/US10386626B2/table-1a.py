"""Objective for a stereo endoscope, 2.36 mm, f/2.94, 80 degrees, visible and infrared. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.12  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00511571, -0.0169659, 0.0106248, -0.00487109),
    7: (0.0, 0.028874, 0.00977809, -0.000142912, 0.00672231),
    15: (0.0, -0.0346977, -0.00408369, -0.000926952, -0.000432918),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.1997, 0.2, 1.8866),  # 1
    (1.5174308112, 0.8234, None),
    (-32.9231, 0.2, 1.5924),
    (3.4946, 0.1549, None),
    (2.1633, 1.2998, 1.81),  # 5
    (5.4413, 1.0259, 2.0017),
    (6.1577003058, 0.4489, None),
    (INF, 0.0708, None),
    (2.37, 0.2, 1.8506),
    (1.532, 1.6604, 1.5924),  # 10
    (-2.3902, 0.1, None),
    (4.2639, 1.6624, 1.4588),
    (-1.5713, 0.2, 1.7143),
    (38.2137, 1.4227, None),
    (-2.7350888154, 0.383, 1.772),  # 15
    (-3.3581, 0.5, None),
    (INF, 0.1, 1.4585),
    (INF, 0.2514, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10386626B2/table-1a")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["m"] = abs(magnification(lens))
out["f"] = None  # this program cannot calculate it
out["bf0"] = None  # this program cannot calculate it
out["h"] = None  # this program cannot calculate it
print(json.dumps(out))
