"""Zoom lens, 9 elements, 5.963 to 17.92 mm, f/2.83 to 3.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d10, d11, d14, d17, d21
    1: (12.07, 1.65, 1.43, 5.7, 4.24, 1.34),
    2: (3.24, 10.49, 2.38, 6.73, 2.26, 1.24),
    3: (0.8, 12.92, 7.19, 2.99, 1.19, 1.15),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 2.33447e-05, 9.26176e-07),
    8: (0.0, -9.4123e-05, -8.5174e-07),
    15: (0.0, -0.00018705, -7.75271e-05),
    17: (0.0, 0.000613858, -4.72544e-05),
}  # fmt: skip


def rows(d7, d10, d11, d14, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (23.87, 1.1, 1.72916),  # 1
        (10.163, 3.4, None),
        (INF, 12.5, 1.8061),
        (INF, 0.4, None),
        (65.968, 2.2, 1.8061),  # 5
        (34.34, 0.7, 1.497),
        (16.507, d7, None),
        (12.709, 3.5, 1.691),
        (-12.0, 0.7, 1.84666),
        (-19.22, d10, None),  # 10
        (INF, d11, None),
        (-11.798, 0.7, 1.51823),
        (9.026, 1.6, 1.816),
        (28.27, d14, None),
        (17.528, 3.5, 1.43875),  # 15
        (-6.2, 0.35, 1.42001),
        (-7.105, d17, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),
        (INF, 0.6, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7848030B2/embodiment-11")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
