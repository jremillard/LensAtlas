"""Projection television lens, 5 lenses, F/1, f = 84.62 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -1.054e-06, 1.06e-10, 9.952e-13, -2.631e-16),
    2: (0.0, -7.342e-07, 1.375e-09, 4.902e-13, -1.054e-16),
    3: (0.0, 9.957e-06, -4.406e-09, 1.605e-12, -2.857e-16),
    4: (0.0, 9.054e-06, -5.361e-09, 1.989e-12, -3.855e-16),
    7: (0.0, -2.554e-06, 8.177e-10, -3.676e-12, 1.637e-15),
    8: (0.0, -1.854e-06, 2.04e-09, -4.488e-12, 2.168e-15),
    9: (-1.0, 5.018e-06, -5.007e-09, 2.482e-12, -3.817e-16),
    10: (-0.9, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.118, 9.0, 1.492),  # 1
    (8998.249, 15.795, None),
    (-58.816, 5.0, 1.492),
    (-84.281, 7.1, None),
    (62.391, 20.278, 1.519),  # 5
    (-863.923, 29.434, None),
    (391.064, 10.5, 1.491),
    (-131.373, 34.0, None),
    (-27.116, 3.2, 1.491),
    (-40.0, 5.0, 1.433),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-6")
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
