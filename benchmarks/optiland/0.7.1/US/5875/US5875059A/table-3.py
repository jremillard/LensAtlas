"""Zoom lens for a small image sensor, 6 elements, 4.6 to 7.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d9, d13
    1: (6.84, 2.35, 0.9268146),
    2: (3.256, 5.933, 0.7724837),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000675, 2.21e-06, 0.0),
    3: (0.0, -0.000364, 2.664e-05, -1.07e-06),
    4: (0.0, 0.000364, -2.664e-05, 1.07e-06),
}  # fmt: skip


def rows(d2, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (40.6504, 1.4, 1.62),  # 1
        (3.393, d2, None),
        (9.8707, 1.597, 1.8),
        (-9.8707, 2.347, None),
        (INF, 0.458, None),  # 5
        (43.282, 0.93, 1.78),
        (3.804, 0.098, None),
        (4.665, 2.68, 1.51),
        (-4.665, d9, None),
        (INF, 3.02, 1.54),  # 10
        (INF, 0.729, None),
        (INF, 0.762, 1.53),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5875059A/table-3")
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
print(json.dumps(out))
