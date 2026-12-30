"""Projection lens, 6 elements, 135 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.689418, 4.69642e-08, -3.39527e-12, 4.58348e-15, 1.88991e-19),
    2: (0.0, 1.04113e-07, 8.82672e-12, 1.89312e-15, 4.80433e-19),
    7: (3.34565, 4.28321e-08, 5.99839e-11, 2.13308e-15, -4.03161e-18),
    8: (0.0, 1.50827e-07, 7.09977e-11, -9.03071e-15, -3.06209e-18),
    9: (-0.521866, -1.37984e-06, 4.65791e-10, -1.31671e-13, 4.80722e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (142.525, 13.2, 1.493834),  # 1
    (434.415, 56.25, None),
    (131.98, 26.5, 1.518253),
    (-177.338, 0.5, None),
    (-169.475, 4.8, 1.624084),  # 5
    (726.239, 16.3, None),
    (182.769, 16.3, 1.493834),
    (-215.972, 75.01, None),
    (-52.111, 5.0, 1.493834),
    (-61.111, 9.0, 1.4),  # 10
    (INF, 10.4, 1.54),
    (INF, -14.97736, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4950062A/embodiment-2")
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
