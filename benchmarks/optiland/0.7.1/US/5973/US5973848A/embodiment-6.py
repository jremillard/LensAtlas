"""Projection lens, 9 elements, 20 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (16.490954, 8.08713e-06, -6.18187e-09, 4.02789e-12, -7.20705e-16),
    2: (0.070528, 7.73877e-06, -9.19467e-09, 8.30007e-12, -2.85502e-15),
    17: (-30.0, 8.7363e-06, -2.40649e-08, -1.31285e-11, 2.72775e-14),
    18: (30.0, 1.0444e-05, -1.75524e-08, -1.28337e-11, 2.64017e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (699.24232, 6.41, 1.49091),  # 1
    (412.01572, 0.3, None),
    (80.66004, 2.5, 1.6968),
    (31.67874, 7.54, None),
    (78.7023, 2.5, 1.61293),  # 5
    (52.55744, 1.2, None),
    (62.73434, 2.5, 1.63854),
    (33.61138, 50.0, None),
    (44.45248, 4.0, 1.69894),
    (-312.40651, 0.72, None),  # 10
    (INF, 27.53, None),
    (-32.78267, 2.5, 1.78472),
    (33.16621, 12.21, 1.6968),
    (-61.8731, 0.3, None),
    (47.63476, 15.0, 1.63854),  # 15
    (-71.98256, 0.3, None),
    (82.98694, 2.79, 1.49091),
    (459.11977, 6.0, None),
    (INF, 38.0, 1.5168),
    (INF, 9.147692, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973848A/embodiment-6")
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
