"""Miniature camera lens, 3 elements, 1.1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, -1.288, -2.333, -35.006, 0.0, 0.0, 0.0),
    2: (1.2854, -1.7043, 4.4927, -8.5048, 0.0, 0.0, 0.0),
    4: (-2.2784, -6.3308, -2.5192, -357.17, 17561.0, -94560.0, 0.0),
    5: (-3.5621, -11.946, 108.24, -1161.6, 9002.1, -22990.0, 0.0),
    6: (-1.6507, -4.2389, 19.34, -54.668, 89.851, -81.882, 30.924),
    7: (-6.6831, -1.4062, 3.7828, -5.4794, 1.515, 3.4034, -2.8318),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.85, 0.273, 1.535),  # 1
    (-0.95, -0.014, None),
    (INF, 0.317, None),
    (-0.269, 0.194, 1.53),
    (-0.28, 0.025, None),  # 5
    (0.583, 0.227, 1.543),
    (0.453, 0.2, None),
    (INF, 0.21, 1.517),
    (INF, 0.317, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146378B2/example-2")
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
