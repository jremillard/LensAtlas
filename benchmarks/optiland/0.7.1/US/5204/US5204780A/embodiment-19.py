"""Reproduction lens, 3 elements, 180 mm, f/10. Optiland 0.7.1.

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
DISTANCE = 360.466  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 3.1405e-09, 1.3301e-12, 3.0421e-14, 8.5031e-13, -5.7602e-15, 0.0),
    6: (0.0, 8.7334e-07, 6.0545e-09, -5.3445e-11, 9.3621e-16, 2.9506e-17, -7.3084e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (37.56, 7.7, 1.805),  # 1
    (127.84, 3.95, None),
    (-545.95, 2.4, 1.584),
    (30.72, 13.27, None),
    (216.19, 5.01, 1.4914),  # 5
    (-90.58, 329.952953, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5204780A/embodiment-19")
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
