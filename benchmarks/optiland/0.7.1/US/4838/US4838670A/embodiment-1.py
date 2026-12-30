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
DISTANCE = 845.18  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.60725e-07, -6.56669e-10, 3.31164e-14, 0.0),
    2: (0.0, -5.4827e-07, -1.78502e-10, -1.40921e-14, 0.0),
    3: (0.0, -1.07686e-07, 3.94051e-10, -1.07111e-13, 0.0),
    8: (0.0, -1e-07, -1.74224e-10, 3.31455e-14, 0.0),
    9: (-4.06477, -7.81899e-06, 3.68424e-09, -1.72102e-12, 2.89531e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (100.0, 15.0, 1.49425),  # 1
    (-212.048, 16.09, None),
    (-354.442, 3.5, 1.5713),
    (88.851, 5.4, None),
    (101.213, 28.0, 1.59162),  # 5
    (-110.245, 1.0, None),
    (267.937, 13.0, 1.49425),
    (-189.914, 44.1, None),
    (-42.093, 3.5, 1.49425),
    (INF, 13.0, 1.4119),  # 10
    (INF, 11.5, 1.5423),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838670A/embodiment-1")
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
