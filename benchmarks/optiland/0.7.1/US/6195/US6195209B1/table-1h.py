"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1H. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 989.871  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.593e-07, 8.2239e-09, -7.0588e-11, 7.1058e-14, 1.3597e-16, -1.5686e-19),
    2: (-0.87623, 2.4857e-05, -4.0707e-08, 1.484e-09, -7.8653e-12, -1.4656e-14, 1.2211e-16),
    13: (0.0, 1.4517e-05, 2.2248e-08, -1.3968e-10, 6.5242e-13, -1.6562e-15, 2.2768e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (88.3121, 3.32, 1.49174),  # 1
    (10.934, 17.7133, None),
    (-90.1977, 1.66, 1.713),
    (55.5315, 5.395, 1.69894),
    (-36.9749, 16.0215, None),  # 5
    (INF, 16.75151, None),
    (INF, 7.885, 1.48749),
    (-17.4485, 1.66, 1.80518),
    (-45.6537, 0.415, None),
    (73.8137, 8.3, 1.58913),  # 10
    (-31.7233, 0.415, None),
    (-332.0, 4.98, 1.49174),
    (-43.6995, 5.554, None),
    (INF, 30.0, 1.5168),
    (INF, 2.75, 1.45846),  # 15
    (INF, 5.01303, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-1h")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
