"""Projection lens for a television tube, wide angle, F/1. Optiland 0.7.1.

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
DISTANCE = 701.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.8137, -1.5886e-06, -3.346e-09, 2.5926e-12, -5.6081e-16),
    2: (2.3921, -1.5798e-06, -2.5927e-09, 2.6404e-12, -5.8014e-16),
    5: (-68.5873, 6.9339e-07, -5.6883e-10, -1.6146e-13, -5.1634e-17),
    6: (-143.9, -8.311e-07, 1.6224e-09, -1.2352e-12, 1.9594e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.39, 7.049, 1.4936),  # 1
    (133.892, 18.843, None),
    (77.574, 17.3, 1.59096),
    (-106.273, 24.974, None),
    (249.038, 8.012, 1.4936),  # 5
    (-208.647, 22.6, None),
    (-38.823, 3.0, 1.51827),
    (-100.0, 2.0, 1.41),
    (INF, 13.8, 1.5401),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5029993A/table-7")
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
out["magnification"] = abs(magnification(lens))
out["focus"] = None  # this program cannot calculate it
print(json.dumps(out))
