"""Projection lens, 3 elements, 160 mm, f/1.25. Optiland 0.7.1.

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
DISTANCE = 1306.061502  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.61639e-08, 9.98697e-13, 2.68664e-17, 2.74747e-22),
    6: (-0.877846, 3.16279e-08, 8.6381e-13, -4.84206e-17, 1.37543e-21),
    7: (-1.31926, -5.74981e-07, 3.91073e-10, -1.26027e-13, 1.3259e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.0, 1.492),  # 1
    (INF, 155.0, None),
    (192.441, 28.0, 1.51633),
    (-595.394, 1.0, None),
    (279.615, 15.0, 1.492),  # 5
    (-501.799, 153.0, None),
    (-76.225, 4.0, 1.492),
    (INF, 8.19, None),
    (INF, 10.0, 1.51633),
    (INF, -0.004412, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666261A/embodiment-2")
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
