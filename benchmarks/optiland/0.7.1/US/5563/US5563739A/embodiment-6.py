"""Zoom lens, 8 elements, 28.8 to 77.6 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (39.3853, 0.0, 42.6827),
    2: (13.3594, 7.0, 52.6485),
    3: (0.7843, 14.0, 67.7359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.1713, 5.3206e-06, 6.922e-09, -9.3251e-12, 8.571e-14),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (88.29, 1.7, 1.88067),  # 1
        (22.085, 6.7, None),
        (148.413, 0.03, 1.49521),
        (82.0, 1.7, 1.88067),
        (35.649, 2.04, None),  # 5
        (33.494, 5.3, 1.79504),
        (427.378, d7, None),
        (INF, 0.0, None),
        (24.453, 3.9, 1.48749),
        (-484.479, 0.1, None),  # 10
        (19.112, 3.0, 1.62014),
        (59.638, 4.5, None),
        (-166.912, 3.45, 1.79504),
        (14.959, 1.2, None),
        (32.079, 4.0, 1.66446),  # 15
        (-57.122, d16, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5563739A/embodiment-6")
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
