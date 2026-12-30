"""Camera lens, 21 elements, 397.04 mm, f/4.08. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.79878e-12, 2.33079e-16, -1.40368e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (156.124, 13.2, 1.48749),  # 1
    (-2886.966, 8.0, None),
    (76.617, 12.9, 1.48749),
    (168.575, 0.2, 1.63387),
    (169.701, 0.0, 1001.0),  # 5
    (169.703, 0.2, 1.69534),
    (170.852, 48.08, None),
    (180.665, 3.2, 1.8),
    (40.697, 10.0, 1.48749),
    (1084.061, 0.68, None),  # 10
    (54.271, 8.69, 1.51633),
    (-447.828, 2.8, 1.8044),
    (46.351, 3.7, None),
    (47.57, 7.0, 1.74077),
    (-115.256, 1.7, 1.83481),  # 15
    (133.131, 5.0, None),
    (INF, 18.0, None),
    (577.099, 2.1, 1.8081),
    (-145.746, 0.85, 1.83481),
    (42.582, 29.01, None),  # 20
    (42.464, 1.0, 1.92286),
    (25.851, 5.0, 1.59551),
    (-83.286, 3.6, None),
    (2970.173, 3.0, 1.8081),
    (-35.882, 0.9, 1.6968),  # 25
    (27.588, 3.79, None),
    (-62.07, 0.9, 1.804),
    (44.217, 3.3, None),
    (62.869, 7.04, 1.76182),
    (-20.662, 2.0, 1.92286),  # 30
    (-98.631, 0.2, None),
    (55.218, 7.3, 1.6398),
    (-27.865, 2.2, 1.92286),
    (-45.752, 33.04, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10386617B2/example-5")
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
