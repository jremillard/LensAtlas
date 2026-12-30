"""Projection lens for a television set, 3 thin plastic elements with Fresnel surfaces, 257 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.68271e-08, -5.07704e-11, 9.35965e-15, -1.1486e-18),
    4: (0.0, -1.13048e-06, 7.14417e-11, 7.82762e-15, -6.72932e-18),
    6: (0.0, 8.8258e-07, -1.54914e-10, 1.63684e-14, -7.48399e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (89.49887, 2.286, 1.491),  # 1
    (137.05078, 71.68642, None),
    (INF, 64.8589, None),
    (-196.36142, 2.286, 1.491),
    (-70.29196, 21.82114, None),  # 5
    (-711.96762, 2.286, 1.491),
    (337.6295, 204.602, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4293196A/embodiment-2")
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
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
