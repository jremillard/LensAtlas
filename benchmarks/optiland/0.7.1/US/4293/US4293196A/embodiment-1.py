"""Projection lens for a television set, 3 thin plastic elements with Fresnel surfaces, 338 mm, f/1.56. Optiland 0.7.1.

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
    1: (0.0, -2.22975e-08, -2.10364e-12, 9.54671e-17, -6.13815e-21),
    4: (0.0, -4.2841e-07, 2.05795e-11, -8.56323e-16, -1.40819e-19),
    6: (0.0, 3.58809e-07, -2.8901e-11, 1.38829e-15, -2.82519e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (148.65459, 2.286, 1.491),  # 1
    (345.4146, 124.70638, None),
    (INF, 117.9068, None),
    (-352.43391, 2.286, 1.491),
    (-105.14838, 29.92882, None),  # 5
    (-591.32062, 2.286, 1.491),
    (660.4, 208.29, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4293196A/embodiment-1")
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
