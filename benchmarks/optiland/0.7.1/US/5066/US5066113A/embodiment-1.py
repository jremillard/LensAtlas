"""Projection lens, 8 elements, 175.4 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 5275.18  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, -2.251e-08, 1.125e-11, -7.886e-15, 6.228e-19),
    6: (-0.1473, 4.705e-08, 1.871e-11, -9.903e-15, 1.054e-18),
    12: (-10.9, -7.093e-09, -3.989e-12, -8.666e-15, 7.785e-20),
    13: (47.68, 9.387e-08, -2.129e-11, -2.33e-15, 3.893e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (136.255, 25.7, 1.62286),  # 1
    (211.484, 3.56, None),
    (169.503, 5.0, 1.73432),
    (112.869, 9.0, None),
    (116.966, 30.7, 1.49354),  # 5
    (135.009, 43.6, None),
    (143.609, 44.0, 1.62286),
    (-119.016, 7.0, 1.81265),
    (-179.411, 6.0, None),
    (135.4, 10.0, 1.73432),  # 10
    (112.605, 22.5, None),
    (562.17, 22.0, 1.49354),
    (-642.0, 39.74, None),
    (-80.551, 7.0, 1.62409),
    (INF, 21.0, 1.4349),  # 15
    (INF, 7.0, 1.53604),
    (INF, -0.0009178146, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5066113A/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
