"""Projection lens, 11 elements, 7.24 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.0995, 1.18688e-05, -1.4248e-08, 9.47371e-12, -2.52553e-15),
    2: (-3.79352, 3.94822e-05, -3.9e-08, 7.57086e-12, 1.19914e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (86.48659869, 5.1871647, 1.49),  # 1
    (24.467, 11.5376, None),
    (40.8693, 2.6561, 1.81),
    (18.3644, 15.9798, None),
    (-38.7575, 3.0261, 1.59),  # 5
    (24.2943, 10.9957, 1.62),
    (-205.1236, 58.5787, None),
    (50.4026, 7.4922, 1.67),
    (-39.691, 2.2313, 1.85),
    (-125.8994, 43.1842, None),  # 10
    (-288.8269, 6.7403, 1.49),
    (-13.4153, 1.3607, 1.81),
    (-66.1658, 3.0607, None),
    (52.9875, 7.5045, 1.49),
    (-28.1482, 0.1981, None),  # 15
    (37.7023, 1.6335, 1.79),
    (16.2061, 9.611, 1.5),
    (-52.8655, 6.2521, None),
    (INF, 18.0, 1.52),
    (INF, 4.0, None),  # 20
    (INF, 3.0, 1.49),
    (INF, 0.483, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7505209B2/table-11")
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
