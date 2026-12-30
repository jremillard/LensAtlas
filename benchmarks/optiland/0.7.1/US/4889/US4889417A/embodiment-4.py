"""Projection lens, 4 elements, 160 mm, f/1.33. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.4817e-08, 7.36537e-12, -7.59099e-16, 2.2579e-20),
    6: (68.3274, 6.06811e-08, -4.44908e-13, 2.92297e-16, 1.91941e-22),
    7: (-0.72396, -1.50134e-07, 7.96835e-12, 4.82446e-16, 4.36936e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.49305),  # 1
    (800.0, 154.0, None),
    (194.117, 31.0, 1.51841),
    (-309.555, 0.5, None),
    (361.568, 15.0, 1.49305),  # 5
    (-874.814, 170.0, None),
    (-90.658, 4.0, 1.49305),
    (INF, 7.7, None),
    (INF, 10.0, 1.54),
    (INF, 0.03226305, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4889417A/embodiment-4")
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
