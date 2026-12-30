"""Projection television lens, 7 lenses, F/1.2, f = 136.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1259.5  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    11: (0.0, 0.0, -4.18903e-07, -7.3815e-11, -1.21502e-14, -9.43177e-18),
    12: (0.0, 0.0, 3.29803e-08, 1.11107e-11, 1.28598e-15, 2.31801e-18),
    13: (-0.542427, 1.02948e-11, 5.05489e-08, 0.0, 6.56394e-14, -1.46357e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (197.713, 13.0, 1.72391),  # 1
    (33089.8, 0.98, None),
    (82.68, 15.28, 1.69661),
    (195.221, 7.01, None),
    (1493.969, 4.38, 1.73429),  # 5
    (75.281, 53.01, None),
    (96.073, 27.0, 1.60548),
    (-181.754, 8.25, None),
    (-164.115, 3.5, 1.58975),
    (-430.011, 34.95, None),  # 10
    (407.333, 5.0, 1.4941),
    (-349.353, 33.82, None),
    (-74.735, 3.5, 1.58975),
    (INF, 15.99, 1.41),
    (INF, 7.0, 1.54212),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015076A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
