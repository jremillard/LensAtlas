"""Objective for blue-laser discs with a thin element against coma, NA 0.7, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.002, 0.00042, 0.0, 0.0, 0.0),
    2: (0.0, -0.002, 0.00042, 0.0, 0.0, 0.0),
    3: (-0.65, 0.00146, -0.000538, -0.0002, -3.36e-05, -5.5e-06),
    4: (0.0, 0.0209, -0.00489, 0.000968, -0.000128, 8.13e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.5, 1.5297),  # 1
    (INF, 1.75, None),
    (1.489, 2.0, 1.5066),
    (-4.645, 1.19, None),
    (INF, 0.3, 1.6223),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6898024B2/example-3")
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
