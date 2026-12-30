"""Camera lens, 5 elements, 6.19 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0008638107, -1.227603e-05, 1.150956e-07, 3.479994e-10),
    2: (0.0, 0.001276096, 6.582005e-06, -1.39486e-09, -5.924202e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.3581, 2.21428, 1.713),  # 1
    (4.4127, 3.5, None),
    (8.535, 2.2869, 1.84666),
    (21.4017, 5.34537, None),
    (-24.749, 1.32603, 1.84666),  # 5
    (6.9491, 2.74343, 1.6968),
    (-8.4993, 0.20001, None),
    (11.7674, 2.07174, 1.835),
    (-85.006, 3.0, None),
    (INF, 4.328, 1.51633),  # 10
    (INF, 3.528521, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6222685B1/example-3")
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
