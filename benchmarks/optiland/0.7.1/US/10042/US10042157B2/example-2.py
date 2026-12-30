"""Eyepiece for an electronic viewfinder, 3 elements, 24.59 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.13459, 7.0616e-05, -8.0397e-08, -2.671e-09),
    7: (-2.60623, 0.00038025, 1.5854e-06, 9.5068e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 18.0, None),  # 1
    (78.20808, 2.0, 1.49108),
    (-145.24769, 2.7, None),
    (12.00675, 6.4, 1.52444),
    (-25.04543, 0.8, None),  # 5
    (-111.39414, 3.8, 1.6355),
    (15.28582, 12.8, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10042157B2/example-2")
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
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
