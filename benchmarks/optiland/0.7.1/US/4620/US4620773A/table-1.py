"""Projection television lens, 117.4 mm F/0.95, first version. Optiland 0.7.1.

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
DISTANCE = 1114.96  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.4255, -3.5287e-08, -2.3657e-11, 4.2062e-15, -4.0562e-19),
    3: (0.0, 1.604e-08, 2.0191e-11, -1.3966e-14, 9.6989e-19),
    6: (0.0, 8.668e-07, -7.1927e-10, 4.6958e-13, -1.1984e-16),
    7: (0.4783, -1.766e-07, -5.0111e-10, -3.1723e-13, -1.104e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (276.74, 10.0, 1.4934),  # 1
    (INF, 115.0, None),
    (94.126, 32.0, 1.4934),
    (-230.0, 1.1, None),
    (80.8, 20.0, 1.4934),  # 5
    (100.0, 52.0, None),
    (-64.0, 5.0, 1.4934),
    (INF, 14.9495, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4620773A/table-1")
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
print(json.dumps(out))
