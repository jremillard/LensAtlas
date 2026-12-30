"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.013965, -6.7406e-07, 3.29871e-10, -1.66152e-11, -2.4419e-14),
    6: (-0.004581, -1.20696e-05, 2.31282e-07, -6.93064e-09, 2.30984e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.215, 5.5, 1.72916),  # 1
    (107.097, 2.113, 1.78472),
    (42.713, 0.1, None),
    (14.911, 3.443, 1.84666),
    (10.314, 10.323, None),  # 5
    (-9.086, 2.76, 1.74077),
    (-12.365, 0.1, None),
    (-127.467, 1.0, 1.68893),
    (73.175, 5.569, 1.72916),
    (-21.007, 27.05, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.106708, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-35")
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
