"""Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (36.975, 1.0, 15.0, 5.0, 13.02169),
    2: (17.857, 15.118, 11.453, 8.547, 13.02277),
    3: (1.1, 26.875, 13.198, 6.802, 13.02317),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -9.6729e-05, -5.341e-07, -7.8675e-09),
    10: (0.0, 1.1026e-05, 6.3211e-08, 2.1263e-09),
    12: (0.0, 8.5917e-05, 6.3785e-08, 8.3871e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (33.393, 1.5, 1.84666),  # 1
        (23.0, 1.4, None),
        (24.437, 5.2, 1.713),
        (332.404, d4, None),
        (-269.129, 1.2, 1.7725),  # 5
        (8.231, 4.0, None),
        (41.906, 2.2, 1.84666),
        (-196.85, d8, None),
        (INF, d9, None),
        (14.17, 1.5, 1.84666),  # 10
        (8.975, 7.3, 1.67),
        (-55.734, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-31")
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
