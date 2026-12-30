"""Wide-angle lens, 13 elements, 24.55 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.5766e-06, -9.40593e-09, 5.84551e-12, -3.17028e-14),
    23: (0.0, -1.09975e-05, -1.48146e-09, -9.36205e-12, -5.31145e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (61.88, 2.994, 1.83481),  # 1
    (27.026, 8.344, None),
    (71.747, 3.0, 1.58313),
    (25.706, 6.931, None),
    (92.706, 4.947, 1.883),  # 5
    (-127.713, 0.697, None),
    (-97.467, 2.5, 1.497),
    (39.023, 5.825, 1.83481),
    (-1070.546, 3.788, None),
    (46.333, 5.979, 1.83481),  # 10
    (-47.248, 1.9, 1.54814),
    (21.482, 5.068, None),
    (-53.687, 1.4, 1.65412),
    (197.561, 0.15, None),
    (29.239, 6.73, 1.43387),  # 15
    (-44.333, 2.594, None),
    (INF, 7.213, None),
    (-17.904, 3.777, 1.60311),
    (-15.383, 2.15, 1.80518),
    (-48.206, 0.25, None),  # 20
    (97.922, 8.536, 1.618),
    (-29.308, 0.25, None),
    (-162.434, 5.284, 1.804),
    (-36.488, 38.799, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7715117B2/example-1")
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
