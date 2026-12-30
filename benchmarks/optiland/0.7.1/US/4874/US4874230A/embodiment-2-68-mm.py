"""Zoom lens, 7 elements, 68 mm, f/5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.0, -0.014938, 0.000189104, -8.34206e-05, 2.8779e-07, 3.83099e-07, -1.15935e-09, 2.19512e-09, -6.18675e-10, -6.82265e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.338, 2.54, 1.7725),  # 1
    (33.153, 1.11, None),
    (-29.725, 1.0, 1.80518),
    (-95.448, 1.24, None),
    (13.408, 0.95, 1.76182),  # 5
    (10.403, 1.3, None),
    (116.171, 1.64, 1.54041),
    (-23.485, 1.0, None),
    (INF, 1.01, None),
    (2988.989, 2.67, 1.4059),  # 10
    (-12.161, 0.79, None),
    (-9.853, 4.25, 1.5927),
    (-10.508, 3.4, None),
    (-12.7343, 1.4, 1.60311),
    (2379.41, 31.99349, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4874230A/embodiment-2-68-mm")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
