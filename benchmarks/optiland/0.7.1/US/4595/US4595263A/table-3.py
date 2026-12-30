"""Projection television lens of three lenses for a curved tube, 89.3 mm F/1.0. Optiland 0.7.1.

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
DISTANCE = 750.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -6.521e-08, -2.2e-10, 4.278e-14, 5.72e-18),
    4: (0.0, 1.338e-06, 4.718e-10, 1.058e-13, 1.786e-18),
    5: (0.0, -2.446e-07, 9.434e-11, -1.444e-14, -4.9e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (63.08, 22.73, 1.5727),  # 1
    (239.47, 11.59, None),
    (1008.37, 5.07, 1.5727),
    (546.09, 23.01, None),
    (179.01, 28.7, 1.5727),  # 5
    (-85.69, 41.74, None),
    (-104.52, 12.0, 1.52),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4595263A/table-3")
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
