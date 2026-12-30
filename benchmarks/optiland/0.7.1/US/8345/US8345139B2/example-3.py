"""Viewfinder eyepiece, 3 elements, 22.31 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d7
    1: (11.89, 20.24),
    2: (15.13, 17.0),
    3: (16.35, 15.78),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.79988, 3.06656e-05, -2.25923e-08, 1.70587e-10),
    3: (5.54314, 1.43005e-05, -1.2779e-08, -4.39255e-11),
    6: (-0.154392, -6.19599e-05, 4.0553e-07, -4.48876e-10),
    7: (1.36022, 1.11235e-06, 1.21699e-07, 2.65862e-09),
}  # fmt: skip


def rows(d1, d7):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (12.812, 12.0, 1.49171),
        (-125.406, 2.4, None),
        (43.013, 1.5, 1.84666),
        (16.582, 1.6, None),  # 5
        (15.879, 7.2, 1.49171),
        (-35.745, d7, None),
        (INF, 0.0, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345139B2/example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
