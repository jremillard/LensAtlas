"""Infrared lens, 4 elements, 2.52 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.9854, 0.051703, 0.029749, -0.26234, 0.83016, -1.326, 0.67208),
    3: (-58.734, 0.11583, -0.40107, 1.2453, -3.028, 2.4666, 0.10341),
    5: (-187.33, -0.23906, -0.16786, 0.15452, -1.8671, 3.3053, -3.6288),
    6: (-2.306, -0.16839, 0.076889, -0.48132, 0.76365, -0.69186, 0.25833),
    7: (0.37357, 0.036741, -0.083929, -0.10778, 0.58965, -0.46881, 0.11719),
    8: (-1.0406, 0.18256, -0.26664, 0.13605, -0.0053917, 0.010448, -0.0070375),
    9: (-13.743, 0.045416, -0.21488, 0.21163, -0.10522, 0.025824, -0.0024802),
    10: (-4.3031, -0.080305, 0.014138, 0.0071845, -0.0053835, 0.0011975, -9.1525e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.769, 0.381, 1.6127),
    (3.934, 0.081, None),
    (INF, 0.418, None),
    (-9.761, 0.445, 1.6127),  # 5
    (-4.927, 0.266, None),
    (-1.513, 0.732, 1.6127),
    (-0.799, 0.032, None),
    (1.521, 0.455, 1.6127),
    (0.727, 0.638, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.4, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564393B2/embodiment-1")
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
