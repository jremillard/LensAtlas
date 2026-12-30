"""Zoom lens, 7 elements, 4.50832 to 12.89769 mm, f/2.5349 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (12.95262, 1.68696, 1.18583, 1.2),
    2: (5.65324, 5.94052, 1.19589, 1.2),
    3: (2.0, 13.18015, 0.57807, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00041467, -4.7647e-06, -2.6213e-08),
    8: (0.0, -0.0005295, 1.0863e-07, -3.1802e-06),
    12: (0.0, 0.0015348, 8.2051e-05, -7.2915e-09),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-14880.0, 0.8, 1.6935),  # 1
        (9.3799, 0.3, None),
        (10.2288, 0.8, 1.757),
        (5.3486, 1.7182, None),
        (7.2124, 2.0519, 1.84666),  # 5
        (12.3788, d6, None),
        (INF, 1.0, None),
        (4.3412, 3.0928, 1.8061),
        (-175.9817, 0.5, 1.84666),
        (3.5171, 0.7411, None),  # 10
        (5.4392, 1.5159, 1.6935),
        (27.142, d12, None),
        (47.2987, 1.7503, 1.8061),
        (-14.9152, d14, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6538824B1/example-3")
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
