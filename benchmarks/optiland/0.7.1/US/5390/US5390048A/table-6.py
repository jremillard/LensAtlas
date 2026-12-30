"""Projection lens, 9 elements, 58.871 mm, f/4. Optiland 0.7.1.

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
DISTANCE = 859.7812  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.377837, -2.34851e-07, 4.6747e-12, 2.11586e-16, 2.25164e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (140.785, 3.0, 1.59143),  # 1
    (44.731, 11.0, None),
    (208.67, 8.5, 1.62408),
    (-247.3, 0.2, None),
    (89.943, 3.0, 1.66152),  # 5
    (47.174, 56.86, None),
    (-626.202, 2.0, 1.6966),
    (33.179, 7.5, 1.62408),
    (-350.264, 64.79, None),
    (-191.008, 2.0, 1.79192),  # 10
    (143.188, 7.6, 1.51825),
    (-104.504, 0.3, None),
    (-319.534, 6.7, 1.51825),
    (-91.674, 0.2, None),
    (249.803, 8.5, 1.51825),  # 15
    (-104.015, 170.6307, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/table-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
