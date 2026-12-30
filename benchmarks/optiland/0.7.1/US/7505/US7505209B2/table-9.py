"""Projection lens, 11 elements, 7.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.9721, 9.19345e-06, -1.0524e-08, 6.64938e-12, -1.65662e-15),
    2: (-3.12148, 3.42407e-05, -3.219e-08, 6.0885e-12, 6.60979e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (73.98326099, 5.81426, 1.49),  # 1
    (23.9547, 12.7476, None),
    (46.256, 2.4504, 1.81),
    (18.7413, 14.4093, None),
    (-37.7267, 2.4203, 1.59),  # 5
    (23.7231, 10.9481, 1.62),
    (-133.1573, 57.0101, None),
    (52.1309, 7.1712, 1.67),
    (-40.8464, 2.7971, 1.85),
    (-130.1547, 43.844, None),  # 10
    (-199.1652, 8.7867, 1.49),
    (-14.2711, 1.3262, 1.81),
    (-66.7175, 3.0105, None),
    (57.085, 9.5318, 1.49),
    (-29.9222, 0.385, None),  # 15
    (35.5914, 1.6676, 1.84),
    (17.2416, 11.0361, 1.5),
    (-60.7403, 7.7594, None),
    (INF, 18.0, 1.52),
    (INF, 4.0, None),  # 20
    (INF, 3.0, 1.49),
    (INF, 0.483, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7505209B2/table-9")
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
