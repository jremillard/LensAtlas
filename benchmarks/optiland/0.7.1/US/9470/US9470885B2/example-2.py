"""Eyepiece for an electronic viewfinder, 4 elements, 24.59 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A6
    4: (-0.4966, 0.0),
    7: (0.0, -6.5762e-07),
    9: (-2.7818, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (-125.0, 1.0, 1.49108),
    (-125.0, 1.5, None),
    (11.57101, 3.0, 1.49108),
    (95.39091, 1.5, None),  # 5
    (-203.88888, 1.5, 1.58518),
    (10.86467, 1.0, None),
    (14.09265, 4.5, 1.49108),
    (-18.46305, 18.5, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9470885B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
