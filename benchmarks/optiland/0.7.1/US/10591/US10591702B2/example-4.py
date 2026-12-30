"""Camera lens, 11 elements, 46.345 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    16: (0.0, 1.7489866e-06, -8.7233527e-07, 7.0254484e-08, 5.3294379e-10, -2.881537e-10, 9.5432233e-12, 1.6172816e-13, -1.4351072e-14, 4.4781065e-16),
    17: (0.0, 1.0380844e-05, -1.5845984e-06, 2.098965e-07, -9.9900471e-09, -4.5119082e-10, 7.101075e-11, -1.5827675e-12, -9.7109551e-14, 3.9948097e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (416.72917, 1.7, 1.56732),  # 1
    (24.64555, 4.906, None),
    (65.14562, 1.5, 1.497),
    (30.43479, 2.623, None),
    (33.15394, 4.145, 1.83481),  # 5
    (72.56619, 7.322, None),
    (26.68456, 6.805, 1.6516),
    (-109.33191, 3.276, None),
    (-94.02283, 8.15, 1.497),
    (-15.60925, 1.01, 1.51742),  # 10
    (-110.21512, 4.586, None),
    (INF, 9.092, None),
    (-14.41805, 1.1, 1.69895),
    (192.33358, 5.869, 1.497),
    (-24.81493, 0.15, None),  # 15
    (135.38687, 8.5, 1.854),
    (-29.82799, 3.151, None),
    (-42.37296, 3.064, 1.85026),
    (-32.31055, 1.51, 1.58144),
    (-351.5013, 25.0, None),  # 20
    (INF, 3.2, 1.5168),
    (INF, 3.526, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10591702B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
