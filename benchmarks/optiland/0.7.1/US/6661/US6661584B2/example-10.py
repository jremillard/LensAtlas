"""Zoom lens, 11 elements, 38.7 to 151.2 mm, f/4.63 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (0.63, 4.91, 10.43, 9.25885),
    2: (4.29, 4.22, 6.83, 21.278107),
    3: (11.93, 5.94, 0.82, 74.967829),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -5.24418e-05, -6.15654e-07, -3.20819e-09),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-23.591, 0.9, 1.84666),  # 1
        (-34.005, 0.12, None),
        (35.795, 2.25, 1.48749),
        (-35.795, d4, None),
        (-27.682, 1.09, 1.772499),  # 5
        (191.36, 0.98, None),
        (4979.008, 1.5, 1.805181),
        (-29.388, 0.98, None),
        (INF, d9, None),
        (-12.501, 0.9, 1.73077),  # 10
        (-25.736, 1.98, None),
        (-31.32, 2.23, 1.48749),
        (-11.033, 0.1, None),
        (27.124, 0.9, 1.84666),
        (16.9, 3.96, 1.51633),  # 15
        (-34.92, d16, None),
        (-44.517, 2.45, 1.84666),
        (-18.8, 0.1, None),
        (-24.521, 1.2, 1.772499),
        (90.405, 4.63, None),  # 20
        (-14.154, 1.35, 1.772499),
        (-52.584, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-10")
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
