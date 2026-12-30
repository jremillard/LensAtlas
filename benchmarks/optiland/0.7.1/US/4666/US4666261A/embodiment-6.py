"""Projection lens, 3 elements, 160.02 mm, f/1.25. Optiland 0.7.1.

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
DISTANCE = 1310.714269  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.74637e-08, 2.45786e-12, 8.2396e-17, 8.97228e-22),
    7: (-1.18107, -5.19915e-07, 3.92757e-10, -1.26009e-13, 1.32592e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.0, 1.492),  # 1
    (INF, 155.0, None),
    (572.281, 23.0, 1.51633),
    (-241.773, 1.0, None),
    (157.916, 23.0, 1.51633),  # 5
    (1974.572, 155.0, None),
    (-75.786, 4.0, 1.492),
    (INF, 6.77, None),
    (INF, 10.0, 1.51633),
    (INF, -0.001631, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666261A/embodiment-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
