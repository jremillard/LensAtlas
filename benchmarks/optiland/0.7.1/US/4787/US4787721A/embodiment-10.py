"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.5733e-06, 2.401e-09, -8.7607e-12, 1.3224e-14, -7.3693e-18),
    11: (0.0, 9.7451e-07, -5.7074e-10, 1.3471e-11, -2.2856e-14, 2.217e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.038, 11.0, 1.60311),  # 1
    (89.697, 3.9, None),
    (200.406, 4.5, 1.4914),
    (419.759, 4.05, None),
    (-115.402, 4.5, 1.84666),  # 5
    (173.053, 6.13, None),
    (98.045, 13.16, 1.7885),
    (-107.103, 12.59, None),
    (389.923, 6.04, 1.67003),
    (-149.987, 10.07, None),  # 10
    (-29.066, 4.53, 1.4914),
    (-222.175, 33.80279, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-10")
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
