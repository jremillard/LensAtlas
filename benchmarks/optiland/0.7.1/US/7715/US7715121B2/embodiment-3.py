"""Wide-angle lens, 14 elements, 20 mm, f/4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.49052, -1.98717e-05, -5.91439e-09, -3.86113e-11, 1.98139e-14),
    28: (0.0, 1.45989e-05, 2.1162e-08, 3.28508e-11, 3.79819e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (56.064, 3.2, 1.80518),  # 1
    (29.0913, 5.7, None),
    (49.066, 3.5, 1.58313),
    (16.9033, 8.38, None),
    (68.06, 5.83, 1.60342),  # 5
    (-85.1111, 0.2, None),
    (-143.0751, 1.8, 1.497),
    (14.6351, 4.82, None),
    (103.3094, 4.24, 1.69895),
    (-59.1749, 1.29, None),  # 10
    (-24.1421, 1.2, 1.60311),
    (-265.1757, 0.2, None),
    (34.6845, 9.83, 1.62588),
    (-33.5764, 4.43, None),
    (INF, 2.19, None),  # 15
    (-38.7928, 1.0, 1.83481),
    (52.2167, 0.2, None),
    (18.2633, 2.82, 1.5927),
    (-70.9081, 0.2, None),
    (34.9432, 1.0, 1.834),  # 20
    (11.3993, 5.95, 1.497),
    (-19.1964, 1.97, None),
    (-13.1581, 1.2, 1.834),
    (-164.6546, 0.15, None),
    (105.7267, 8.63, 1.497),  # 25
    (-16.9574, 0.15, None),
    (-61.8572, 5.0, 1.58313),
    (-26.8314, 52.71, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715121B2/embodiment-3")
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
