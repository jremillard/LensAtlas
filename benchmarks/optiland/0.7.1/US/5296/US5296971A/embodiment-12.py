"""Endoscope objective, 4 elements, 1 mm, f/2.511. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 0.075385, -0.10527, 0.062616),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3375, 1.883),  # 1
    (0.9209, 0.7167, None),
    (2.2429, 1.4831, 1.72),
    (-1.9662, 0.088, None),
    (INF, 0.3552, 1.52287),  # 5
    (INF, 0.0266, None),
    (INF, 0.5506, 1.52),
    (INF, 0.0877, None),
    (2.3798, 0.8765, 1.6968),
    (-1.033, 0.194, 1.84666),  # 10
    (-3.1602, 0.0888, None),
    (INF, 0.3552, 1.52287),
    (INF, 0.4498, None),
    (INF, 0.8881, 1.51633),
    (INF, -0.08640538, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/embodiment-12")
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
