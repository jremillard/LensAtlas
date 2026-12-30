"""Projection lens, 5 elements, 23.053 mm, f/3.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.9601e-06, 2.4697e-09, 4.3064e-13),
    2: (0.0, 1.6712e-06, -8.3494e-09, 3.4131e-11),
    3: (0.0, 9.251e-06, -6.4616e-08, -1.2929e-10),
    4: (0.0, 2.2946e-05, 5.6326e-08, 1.7998e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.3985, 2.0, 1.49084),  # 1
    (24.9425, 55.3159, None),
    (-27.3668, 5.0, 1.49084),
    (-24.8789, 6.0, None),
    (177.99, 17.0, 1.5168),  # 5
    (-28.5371, 10.0, None),
    (71.147, 1.5, 1.846672),
    (24.5363, 17.0, 1.5168),
    (-58.0667, 29.7001, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5822128A/embodiment-2")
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
