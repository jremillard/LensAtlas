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
    1: (-3.9269, -5.3664e-07, -1.3606e-09, -4.1492e-13, 4.0028e-16),
    2: (-3.5202, -5.7934e-07, -9.7981e-10, -3.152e-14, 3.5722e-16),
    5: (-9548.79, 7.0702e-07, -1.4524e-09, 2.665e-12, -1.5654e-15),
    6: (-11.365, 7.5329e-07, 2.5017e-09, -1.2457e-12, 3.0134e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (69.043, 9.0, 1.4936),  # 1
    (120.731, 21.896, None),
    (73.7529, 17.3, 1.62286),
    (-111.438, 22.758, None),
    (-6456.544, 4.012, 1.4936),  # 5
    (-149.016, 19.0, None),
    (-38.0291, 3.0, 1.5401),
    (INF, 4.0, 1.41),
    (INF, 11.28, 1.5401),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5029993A/table-3")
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
