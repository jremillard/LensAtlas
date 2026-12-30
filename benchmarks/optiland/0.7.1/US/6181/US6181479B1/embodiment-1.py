"""Eyepiece, 6 elements, 25.02 mm, f/1.79. Optiland 0.7.1.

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
    4: (0.0, -3.450584e-05, -1.803346e-08, -8.317521e-11, 4.066094e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.0, None),  # 1
    (21.5757, 6.4, 1.713),
    (63.505, 0.74, None),
    (30.731, 3.0, 1.49023),
    (53.9341, 2.36, None),  # 5
    (157.6196, 1.8, 1.84666),
    (23.3182, 1.44, None),
    (33.4705, 7.1, 1.713),
    (-34.03, 0.3, None),
    (72.0373, 4.3, 1.713),  # 10
    (-69.2233, 1.5, 1.84666),
    (-2338.7947, 10.7, None),
    (-40.0, 0.020357, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181479B1/embodiment-1")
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
