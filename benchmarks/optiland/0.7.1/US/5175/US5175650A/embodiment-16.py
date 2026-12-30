"""Endoscope objective, 4 elements, 1 mm, f/4.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.024264, -0.00083617),
    6: (0.0, 0.014631, -0.0072865),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.086, 0.6742, 1.883),  # 1
    (0.7395, 0.8285, None),
    (INF, 0.8699, 1.52287),
    (INF, 0.2611, None),
    (-29.506, 1.3439, 1.72916),  # 5
    (-1.7847, 0.181, None),
    (INF, 1.3484, 1.52),
    (INF, 0.7682, None),
    (3.8053, 1.6352, 1.60311),
    (-1.6747, 0.3262, 1.84666),  # 10
    (-3.2953, 0.5655, None),
    (INF, 2.1748, 1.51633),
    (INF, -0.041815, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175650A/embodiment-16")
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
