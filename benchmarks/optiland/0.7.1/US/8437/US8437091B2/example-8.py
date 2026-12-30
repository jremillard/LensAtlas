"""Wide-angle lens, 3 elements, 0.58 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.04484, -1.84854, 0.686325, 0.585845, -0.352518),
    2: (-1.54285, 13.0316, -79.6331, 191.055, -155.943),
    3: (-10.0, 0.0416902, -38.8644, 360.56, -2279.78),
    4: (-1.0, -1.81157, -4.64127, -9.09302, 182.602),
    6: (-1.0, 1.85088, -83.2064, 636.782, -2022.88),
    7: (1.21, 4.32511, -18.3293, -3.5079, 90.0853),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.32925, 0.273, 1.53),  # 1
    (0.14286, 0.667, None),
    (0.97333, 0.322, 1.53),
    (-0.7929, 0.053, None),
    (INF, 0.226, None),  # 5
    (2.00029, 0.389, 1.53),
    (-0.78622, 0.2, None),
    (INF, 0.3, 1.517),
    (INF, 0.171, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8437091B2/example-8")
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
