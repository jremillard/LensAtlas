"""Projection lens, 5 elements, 1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-885.20352, 0.0290659, 1.91407, -2.76671, 0.899024, 0.840807, 0.422606, -3.12443, -0.076229, -0.865233, 11.8515, 19.1634, -49.7581, 8.26526, 9.65611),
    2: (0.77313, 0.0467163, 2.05579, -2.15195, -0.325343, 4.5337, -3.04617, 2.72758, 4.10609, -51.3537, -225.821, -15.536, 1273.74, 3527.33, -7794.78),
    4: (0.0, 0.0, 0.106453, -1.26085, 3.19168, -1.52412, -6.80541, 12.4574, -5.43317, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, 0.100878, 0.061516, -1.02472, 2.34889, 1.08831, -7.49129, 6.4516, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-60.973, 0.166, 1.491),  # 1
    (0.951, 1.231, None),
    (INF, 0.842, None),
    (-3.441, 0.373, 1.491),
    (-1.053, 0.663, None),  # 5
    (7.976, 0.396, 1.5891),
    (-1.636, 0.006, None),
    (2.076, 0.41, 1.5891),
    (-1.958, 0.063, 1.8052),
    (2.302, 0.628, None),  # 10
    (INF, 1.366, 1.5163),
    (INF, -0.0008029172, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8508853B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
