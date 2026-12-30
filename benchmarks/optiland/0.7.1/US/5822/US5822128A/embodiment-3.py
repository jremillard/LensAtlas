"""Projection lens, 5 elements, 22.84 mm, f/4.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 9.0226e-06, -4.8807e-10, 5.2307e-12),
    2: (0.0, -1.278e-05, 7.3132e-09, -4.0791e-11),
    3: (0.0, 2.5293e-06, -6.0141e-09, -1.0841e-10),
    4: (0.0, 8.1843e-06, -4.1832e-10, 7.577e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (673.8857, 2.0, 1.49084),  # 1
    (16.8044, 62.5572, None),
    (-35.5898, 5.0, 1.49084),
    (-32.3543, 6.0, None),
    (87.1267, 17.0, 1.464501),  # 5
    (-39.4225, 10.0, None),
    (101.8354, 1.5, 1.805189),
    (30.1115, 17.0, 1.464501),
    (-58.7438, 58.4128, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5822128A/embodiment-3")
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
