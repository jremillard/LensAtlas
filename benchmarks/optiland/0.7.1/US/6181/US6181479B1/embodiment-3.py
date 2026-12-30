"""Eyepiece, 6 elements, 27 mm, f/1.94. Optiland 0.7.1.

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
    4: (0.0, -1.8887e-05, 1.217837e-08, -1.415869e-10, 3.072742e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.963, None),  # 1
    (25.5507, 5.095, 1.713),
    (60.9539, 1.595, None),
    (48.1229, 3.454, 1.5067),
    (114.5217, 3.0, None),  # 5
    (-107.9667, 1.5, 1.84666),
    (46.4779, 6.608, 1.713),
    (-41.592, 0.509, None),
    (41.8755, 6.036, 1.713),
    (-68.3444, 1.5, 1.84666),  # 10
    (INF, 13.796, None),
    (-40.0, 0.014788, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181479B1/embodiment-3")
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
