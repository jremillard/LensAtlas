"""Projection television lens of three lenses for a curved tube, 137 mm F/1.0. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.525  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1160.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 8.87e-08, -1.131e-11, 2.566e-16, 0.0),
    4: (0.0, 2.88e-07, 4.906e-11, -4.938e-15, 3.06e-18),
    5: (0.0, -8.359e-08, 1.48e-11, -1.753e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (95.89, 33.0, 1.49),  # 1
    (2390.0, 34.15, None),
    (INF, 8.5, 1.49),
    (-939.82, 46.32, None),
    (200.31, 29.96, 1.49),  # 5
    (-129.73, 47.75, None),
    (-133.33, 15.0, 1.52),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4595263A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_picture"] = None  # this program cannot calculate it
print(json.dumps(out))
