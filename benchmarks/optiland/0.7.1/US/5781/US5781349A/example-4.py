"""Zoom lens, 14 elements, 108.8 to 163.4 mm, f/3.6 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d12, d28
    1: (27.91, 201.231927),
    2: (13.18, 235.780689),
    3: (3.37, 270.337218),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.8253, 2.505e-07, 4.381e-12, 8.135e-14, -4.999e-17, 1.856e-20),
    28: (-0.6804, 5.32e-07, 2.211e-10, -2.379e-13, 1.987e-16, -5.833e-20),
}  # fmt: skip


def rows(d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (71.79, 5.0, 1.51633),  # 1
        (49.5, 20.57, None),
        (94.29, 3.7, 1.51633),
        (53.24, 5.2, None),
        (51.82, 8.1, 1.51633),  # 5
        (156.15, 3.15, None),
        (-566.78, 2.35, 1.51633),
        (114.71, 28.86, None),
        (-44.22, 2.3, 1.60311),
        (130.11, 0.27, None),  # 10
        (147.84, 6.7, 1.834),
        (-129.68, d12, None),
        (2232.65, 5.25, 1.51633),
        (-156.23, 4.53, None),
        (-54.55, 2.7, 1.62299),  # 15
        (-74.79, 0.2, None),
        (74.79, 12.4, 1.48749),
        (-118.72, 18.44, None),
        (-104.94, 2.3, 1.7859),
        (142.25, 1.21, None),  # 20
        (253.0, 9.5, 1.48749),
        (-66.51, 3.39, None),
        (-58.58, 2.9, 1.7859),
        (-158.79, 0.2, None),
        (774.64, 8.7, 1.497),  # 25
        (-81.74, 0.2, None),
        (800.46, 7.05, 1.48749),
        (-110.0, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5781349A/example-4")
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
