"""Zoom projection lens, 14 elements, 15.95 to 30.89 mm, f/2.29 to 3.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d24, d28
    1: (1.12, 26.46, 34.0, 0.4898894),
    2: (6.3, 12.38, 42.89, 0.4895126),
    3: (3.8, 0.79, 56.98, 0.4612306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.506884, 3.97182e-05, -1.14544e-07, 1.25047e-09, -7.25095e-12, 2.3054e-14),
    19: (8.41863, 2.53863e-05, 1.35648e-08, -2.05842e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d24, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (132.681, 2.37, 1.48749),  # 1
        (-355.002, d2, None),
        (84.046, 2.0, 1.8061),
        (13.513, 6.85, None),
        (-24.731, 1.75, 1.67003),  # 5
        (43.074, 3.7, 1.7552),
        (-26.765, 1.96, None),
        (-12.984, 1.4, 1.8042),
        (-32.423, 0.2, None),
        (-153.272, 2.35, 1.48749),  # 10
        (-34.18, 2.37, None),
        (-233.815, 2.31, 1.54814),
        (-37.948, d13, None),
        (25.432, 5.73, 1.497),
        (-59.494, 0.2, None),  # 15
        (86.344, 2.0, 1.48749),
        (400.0, 5.98, None),
        (-28.66, 4.5, 1.8061),
        (-68.645, 5.73, None),
        (-270.653, 3.81, 1.58144),  # 20
        (-26.139, 0.2, None),
        (-400.0, 1.4, 1.801),
        (21.248, 7.02, 1.497),
        (-35.697, d24, None),
        (-100.0, 3.0, 1.7725),  # 25
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48736),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7423812B2/table-3")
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
