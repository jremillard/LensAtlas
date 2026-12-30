"""Projection television lens, F/0.9, glass lens in the middle. Optiland 0.7.1.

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
DISTANCE = 1230.361  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-13.67, -1.208e-08, -1.366e-11, 2.585e-15, -1.869e-19),
    5: (0.0, 3.297e-07, 5.366e-11, 3.668e-15, 1.278e-17),
    6: (0.0, 1.084e-06, -5.694e-10, 3.706e-13, -6.661e-17),
    7: (-0.3, -3.666e-06, 7.146e-10, 2.208e-13, -1.362e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (364.876, 10.0, 1.4936),  # 1
    (-734.887, 120.0, None),
    (92.869, 32.0, 1.5403),
    (697.941, 12.16, None),
    (95.724, 20.0, 1.4936),  # 5
    (635.924, 50.019, None),
    (-74.495, 3.0, 1.4936),
    (INF, 11.53917, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4620773A/table-5")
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
print(json.dumps(out))
