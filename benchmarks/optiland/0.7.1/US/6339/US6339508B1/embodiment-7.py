"""Camera lens, 6 elements, 4.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.0002494, 6.4183e-06, 1.9672e-07, 0.0),
    12: (0.0, 0.0015616, -3.6288e-05, 3.4761e-06, -2.0162e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.829, 0.8, 1.48749),  # 1
    (5.794, 1.46, None),
    (44.935, 0.8, 1.48749),
    (7.189, 9.7, None),
    (INF, 1.0, None),  # 5
    (369.947, 1.71, 1.6935),
    (-8.716, 2.12, None),
    (5.117, 3.35, 1.61272),
    (-21.161, 0.78, 1.80518),
    (3.964, 1.49, None),  # 10
    (14.527, 3.06, 1.58913),
    (-5.306, 0.5, None),
    (INF, 0.8, 1.51633),
    (INF, 1.61, 1.54771),
    (INF, 0.8, None),  # 15
    (INF, 0.75, 1.51633),
    (INF, 1.19, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6339508B1/embodiment-7")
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
