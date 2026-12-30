"""Projection lens, 4 elements, 160 mm, f/1.25. Optiland 0.7.1.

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
DISTANCE = 1333.95721  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.30179, -5.77403e-08, -5.72068e-13, -2.21779e-16, 6.23715e-21),
    5: (-3.93671, -5.36069e-08, -1.88414e-12, 7.85897e-17, -1.29098e-20),
    7: (-0.985658, -2.49975e-07, 2.41518e-11, 1.81392e-16, 3.99397e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (850.0, 7.0, 1.492),  # 1
    (INF, 134.0, None),
    (173.009, 20.0, 1.51633),
    (-1000.0, 1.0, None),
    (1000.0, 18.0, 1.492),  # 5
    (-239.234, 149.0, None),
    (-78.626, 4.0, 1.492),
    (INF, 4.03, None),
    (INF, 10.0, 1.51633),
    (INF, -0.002826, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666261A/embodiment-4")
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
