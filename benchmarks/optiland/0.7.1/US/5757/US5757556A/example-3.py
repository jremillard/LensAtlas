"""Zoom lens, 6 elements, 32.5 to 65 mm, f/4 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (8.61, 9.480008),
    2: (3.94, 23.820043),
    3: (1.11, 41.231233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001525, 7.046e-07, 2.937e-08, 0.0),
    10: (0.0, -4.656e-05, -1.927e-08, -4.801e-09, 8.458e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (13.45, 1.5, 1.548141),  # 1
        (15.81, 0.67, None),
        (-236.05, 1.06, 1.658296),
        (95.24, 3.48, None),
        (75.34, 1.12, 1.846659),  # 5
        (21.5, 0.94, None),
        (24.95, 4.42, 1.622799),
        (-12.65, d8, None),
        (-33.58, 2.5, 1.68893),
        (-21.9, 4.87, None),  # 10
        (-10.29, 1.44, 1.693501),
        (-91.75, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757556A/example-3")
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
