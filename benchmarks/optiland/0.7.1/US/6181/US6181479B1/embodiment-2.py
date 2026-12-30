"""Eyepiece, 6 elements, 25.03 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.994343e-05, -1.955347e-09, -2.219328e-10, 3.995139e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 25.0, None),  # 1
    (22.5279, 4.487, 1.713),
    (36.0209, 1.066, None),
    (25.9026, 4.11, 1.49023),
    (87.0748, 1.708, None),  # 5
    (272.3953, 1.5, 1.84666),
    (28.6153, 9.495, 1.6228),
    (-32.1562, 0.3, None),
    (52.9744, 3.996, 1.713),
    (-121.546, 1.5, None),  # 10
    (-50.0, 1.5, 1.84666),
    (-200.0, 10.24, None),
    (-32.0, 0.016222, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6181479B1/embodiment-2")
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
