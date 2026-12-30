"""Zoom objective of a camera finder, 5 elements, at focal length 12.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 9.9485e-05, -2.7888e-07, 9.1165e-09, 0.0),
    11: (0.0, 3.0403e-05, 8.3713e-07, -4.7674e-08, 7.8973e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-193.9146, 1.5593, 1.49216),  # 1
    (19.5937, 13.499, None),
    (INF, 10.854, None),
    (26.9942, 2.0006, 1.72916),
    (-70.3255, 1.2097, None),  # 5
    (-13.2007, 1.3403, 1.80518),
    (-56.3597, 1.0002, None),
    (60.6809, 3.0002, 1.49216),
    (-11.1119, 6.156, None),
    (188.4302, 2.4997, 1.49216),  # 10
    (-27.1673, 16.88, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4941012A/example-1")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
