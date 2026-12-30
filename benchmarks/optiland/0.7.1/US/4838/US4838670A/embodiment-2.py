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
DISTANCE = 850.96  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.98141e-07, -3.68145e-10, -5.18148e-14, 0.0),
    2: (0.0, 5.88184e-08, -5.73204e-11, -1.31709e-13, 0.0),
    3: (0.0, 3.49194e-07, 2.45223e-10, -1.44608e-13, 0.0),
    8: (0.0, 1.0399e-07, -1.49714e-10, 3.79502e-14, 0.0),
    9: (-2.92582, -6.49927e-06, 2.15944e-09, -9.65528e-13, 1.58834e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (87.837, 12.0, 1.49425),  # 1
    (300.007, 2.38, None),
    (141.212, 3.5, 1.5713),
    (91.737, 20.33, None),
    (104.557, 30.0, 1.59162),  # 5
    (-121.857, 1.0, None),
    (-3570.313, 11.78, 1.49425),
    (-214.323, 46.87, None),
    (-40.404, 3.5, 1.49425),
    (INF, 13.0, 1.4119),  # 10
    (INF, 11.5, 1.5423),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838670A/embodiment-2")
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
