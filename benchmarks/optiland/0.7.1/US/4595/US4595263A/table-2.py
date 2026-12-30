"""Projection television lens of three lenses for a curved tube, 142 mm F/0.95. Optiland 0.7.1.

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
DISTANCE = 1370.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.958e-08, -6.202e-12, 7.273e-16, 8.549e-20),
    4: (0.0, 4.186e-07, 3.424e-11, 6.976e-15, 2.836e-19),
    5: (0.0, -3.47e-08, -7.809e-12, 2.47e-15, -3.791e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.33, 42.8, 1.5727),  # 1
    (1151.1, 17.23, None),
    (INF, 5.0, 1.5727),
    (318.7, 43.16, None),
    (223.69, 40.12, 1.5727),  # 5
    (-139.23, 64.28, None),
    (-156.25, 12.0, 1.52),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4595263A/table-2")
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
