"""Projection television lens, 5 lenses, F/1, f = 90 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 837.14  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.59238, -9.60725e-07, -2.65743e-10, -9.05243e-14, 0.0),
    2: (0.0, -2.68472e-07, -3.6209e-11, -6.50652e-14, 0.0),
    3: (0.0, 7.97598e-08, 4.69099e-11, -1.19729e-14, 0.0),
    8: (0.0, -2.08932e-08, -2.75202e-10, 9.38775e-14, 0.0),
    9: (-3.33883, -5.94195e-06, 1.5504e-09, -4.7509e-13, -4.34793e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (99.972, 16.0, 1.49425),  # 1
    (-209.349, 17.88, None),
    (-150.759, 3.5, 1.592),
    (83.604, 4.23, None),
    (92.831, 30.0, 1.62307),  # 5
    (-109.967, 1.0, None),
    (147.04, 15.0, 1.49425),
    (-191.743, 45.48, None),
    (-43.585, 3.5, 1.49425),
    (INF, 13.0, 1.4119),  # 10
    (INF, 11.5, 1.5423),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838670A/embodiment-4")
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
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
