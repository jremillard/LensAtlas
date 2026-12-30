"""Projection lens for a television tube, 171 mm, F/1.24. Optiland 0.7.1.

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
DISTANCE = 3155.67  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.3531e-07, -2.4488e-12, -1.2515e-14, 9e-19),
    6: (0.0, 2.1085e-08, 5.7437e-12, -1.1273e-14, 1e-18),
    10: (0.0, 4.8046e-07, -7.5855e-12, -1.0961e-14, -7.25e-19),
    11: (0.0, 6.9177e-07, 1.0248e-11, -6.514e-15, -2.6e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (109.3024, 20.0, 1.59142),  # 1
    (183.8506, 8.0, None),
    (166.3703, 8.0, 1.70444),
    (98.9127, 14.0, None),
    (110.1799, 10.0, 1.49416),  # 5
    (141.3717, 66.0, None),
    (122.4549, 41.0, 1.59142),
    (-104.65, 6.0, 1.73432),
    (-187.0275, 25.0, None),
    (900.0, 9.0, 1.49416),  # 10
    (880.0, 58.0, None),
    (-80.551, 7.0, 1.62409),
    (INF, 21.0, 1.41528),
    (INF, 7.0, 1.53604),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5493446A/embodiment-2")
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
print(json.dumps(out))
