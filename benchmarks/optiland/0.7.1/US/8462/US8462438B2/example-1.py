"""Projection lens, 7 elements, 1 mm, f/1.6. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.042587, 0.90505, -1.7954, 1.5571, 0.029342, -2.8488, 3.9593, -1.7344),
    2: (-1.0, 0.20816, -0.32884, 1.8767, -3.8663, 0.89353, 3.5654, -5.7169, 3.0627),
    3: (0.0, 0.0, -0.5166, -0.25239, 0.50526, 0.56154, 0.014494, -0.45202, -0.18101),
    4: (-1.0, 0.0, -0.42206, 0.48631, -0.12231, 0.047472, 1.1832, 1.4333, -2.1683),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.991, 0.14, 1.491),  # 1
    (1.085, 0.39, None),
    (-12.536, 0.09, 1.491),
    (4.375, 1.05, None),
    (4.059, 0.25, 1.7432),  # 5
    (-2.724, 1.7, None),
    (INF, 0.33, None),
    (-2.441, 0.06, 1.8467),
    (3.381, 0.1, None),
    (-7.815, 0.23, 1.713),  # 10
    (-1.669, 0.01, None),
    (2.527, 0.42, 1.4875),
    (-2.567, 0.01, None),
    (2.075, 0.33, 1.4875),
    (-26.516, 0.54, None),  # 15
    (INF, 1.54, 1.5163),
    (INF, -0.004213471, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462438B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
