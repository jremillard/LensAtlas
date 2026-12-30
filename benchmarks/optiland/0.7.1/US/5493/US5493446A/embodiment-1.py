"""Projection lens for a television tube, 171.5 mm, F/1.24. Optiland 0.7.1.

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
DISTANCE = 3165.38  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.08e-07, 9.1364e-12, -1.271e-14, 7.9e-19),
    6: (0.0, 5.9277e-08, 1.8607e-11, -1.1206e-14, 8.99999e-19),
    10: (0.0, 5.0251e-07, 3.9743e-12, -1.2944e-14, -6.6e-19),
    11: (3.0, 7.0825e-07, 2.2425e-11, -7.9135e-15, -2.6e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (110.623, 20.0, 1.59143),  # 1
    (174.644, 11.0, None),
    (159.145, 8.0, 1.734317),
    (101.559, 11.0, None),
    (110.48, 10.0, 1.49416),  # 5
    (139.7, 66.0, None),
    (122.327, 41.0, 1.59143),
    (-103.478, 6.0, 1.734317),
    (-184.645, 25.0, None),
    (1250.0, 9.0, 1.49416),  # 10
    (1190.0, 57.9943, None),
    (-80.551, 7.0, 1.62409),
    (INF, 21.0, 1.41528),
    (INF, 7.0, 1.53604),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5493446A/embodiment-1")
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
