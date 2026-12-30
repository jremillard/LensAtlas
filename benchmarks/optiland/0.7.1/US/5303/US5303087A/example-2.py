"""Camera lens, 7 elements, 90 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.952e-06, 6.801e-10, 2.532e-12),
    6: (0.0, -1.718e-06, 5.731e-10, 2.545e-12),
    12: (0.0, 3.424e-06, -1.292e-11, 1.899e-16),
    13: (0.0, 3.659e-06, 1.542e-10, 3.078e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (203.27, 5.0, 1.71299),  # 1
    (59.45, 65.0, None),
    (-139.45, 5.0, 1.80518),
    (-84.91, 43.0, None),
    (-146.29, 3.0, 1.49171),  # 5
    (-146.29, 55.0, None),
    (-69.93, 5.0, 1.72825),
    (197.91, 16.0, 1.65844),
    (-84.28, 0.5, None),
    (211.75, 14.0, 1.6968),  # 10
    (-148.66, 0.5, None),
    (-474.26, 5.0, 1.49171),
    (-474.26, 183.337157, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5303087A/example-2")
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
