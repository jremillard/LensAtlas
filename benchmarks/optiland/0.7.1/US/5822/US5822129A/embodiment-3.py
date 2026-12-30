"""Projection lens, 6 elements, 22.93 mm, f/3.71. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.7248e-06, -9.84819e-10, 6.85046e-13),
    2: (0.0, -2.21633e-06, -7.99371e-11, 6.54207e-13),
    5: (0.0, 1.3492e-05, -6.87413e-08, 2.29989e-10),
    6: (0.0, 2.23589e-05, 2.07873e-09, 7.51985e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.0, 7.0, 1.49108),  # 1
    (95.0, 3.0, None),
    (128.0936, 2.0, 1.4645),
    (25.0438, 61.0, None),
    (-30.0, 5.0, 1.49108),  # 5
    (-35.0, 6.0, None),
    (2958.7019, 17.0, 1.6968),
    (-31.7573, 10.0, None),
    (48.9228, 1.5, 1.860741),
    (21.5651, 18.0, 1.6968),  # 10
    (82.2723, 32.2606, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5822129A/embodiment-3")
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
