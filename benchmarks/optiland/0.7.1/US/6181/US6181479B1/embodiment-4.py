"""Eyepiece, 6 elements, 27.01 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.056292e-07, -7.819249e-11, -1.051185e-13, -1.01476e-16),
    4: (0.0, -1.449433e-05, -5.846082e-09, -9.769024e-11, -9.624148e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.0, None),  # 1
    (21.2823, 4.6, 1.713),
    (34.8121, 0.3, None),
    (20.7282, 4.6, 1.49023),
    (36.6496, 2.08, None),  # 5
    (49.0229, 1.5, 1.84666),
    (18.7354, 2.45, None),
    (32.3292, 4.6, 1.713),
    (INF, 0.3, None),
    (24.3985, 7.0, 1.713),  # 10
    (-60.6419, 1.5, 1.84666),
    (182.1882, 11.679, None),
    (-40.0, 0.01559, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181479B1/embodiment-4")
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
