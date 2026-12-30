"""Zoom lens, 9 elements, 4.443 to 12.964 mm, f/2.75 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (20.29, 0.19, 0.96),
    2: (9.89, 3.26, 1.27),
    3: (1.7, 11.18, 1.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.23, -0.000248383, -2.50032e-06, 1.41426e-13, -9.76753e-10),
    8: (0.001, -6.03222e-05, -1.53579e-07, -4.56287e-08, 8.0228e-10),
    17: (-0.001, -0.000618342, 7.82501e-07, -5.28304e-09, -5.11357e-16),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (45.674, 1.0, 1.72916),  # 1
        (16.27, 2.23, None),
        (53.871, 1.0, 1.7859),
        (6.933, 2.6, None),
        (14.477, 2.49, 1.84666),  # 5
        (75.13, d6, None),
        (INF, 1.5, None),
        (22.339, 1.97, 1.8061),
        (-32.495, 0.1, None),
        (5.78, 2.43, 1.7859),  # 10
        (4646.777, 0.7, 1.84666),
        (4.287, 1.66, None),
        (-71.661, 1.52, 1.48749),
        (-16.125, d14, None),
        (30.255, 1.89, 1.48749),  # 15
        (224.778, d16, None),
        (-715.92, 2.46, 1.48749),
        (-9.321, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.44, 1.54771),  # 20
        (INF, 0.5, None),
        (INF, 0.7, 1.51633),
        (INF, 1.2, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862408B2/example-2")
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
