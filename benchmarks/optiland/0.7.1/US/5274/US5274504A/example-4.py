"""Zoom lens, 3 elements, 36.18 to 67.7 mm, f/4.63 to 8.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d6, d8
    1: (3.26, 1.0, 26.77, 4.529188),
    2: (3.68, 5.01, 14.35, 21.64813),
    3: (3.94, 4.88, 10.08, 38.60179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000121, -6.97e-07, -2.46e-08, 0.0),
    5: (0.0, -4.4e-05, -4.84e-07, 3.85e-08, -1.21e-09),
    7: (0.0, 1.5e-06, 4.47e-08, 6.82e-10, 3.67e-12),
}  # fmt: skip


def rows(d2, d5, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (21.95, 1.8, 1.78472),  # 1
        (14.89, d2, None),
        (INF, 1.0, None),
        (858.91, 4.0, 1.48749),
        (-10.96, d5, None),  # 5
        (INF, d6, None),
        (-14.44, 1.7, 1.71299),
        (-41.43, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5274504A/example-4")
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
