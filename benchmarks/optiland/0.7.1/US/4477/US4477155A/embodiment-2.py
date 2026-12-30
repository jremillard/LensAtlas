"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, -0.002959, 5.234e-06, -1.039e-05, 2.228e-06, -1.736e-07, -1.146e-08, 2.426e-09, -1.286e-10, 2.268e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.41, 9.19, 1.7725),  # 1
    (123.34, 2.4, None),
    (-202.65, 2.46, 1.84666),
    (61.34, 7.85, None),
    (94.76, 5.16, 1.5927),  # 5
    (-79.92, 15.22, None),
    (-23.57, 3.48, 1.49171),
    (-27.52, 10.71, None),
    (-18.69, 3.48, 1.49171),
    (-23.55, 35.72663, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4477155A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
