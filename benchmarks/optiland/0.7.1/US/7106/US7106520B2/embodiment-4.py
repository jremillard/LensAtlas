"""Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d22
    1: (43.42, 2.91, 15.4, 37.04),
    2: (25.68, 6.39, 11.92, 42.09),
    3: (12.45, 11.5, 6.81, 49.5),
    4: (4.59, 16.31, 2.0, 59.63),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.49e-05, -1.91e-09, -1.39e-10),
    17: (-1.0, -1.555e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (35.101, 1.5, 1.76358),  # 1
        (15.95, 9.81, None),
        (-1344.617, 2.31, 1.68759),
        (26.465, 2.08, None),
        (38.777, 2.25, 1.52538),  # 5
        (33.469, 3.9, None),
        (90.02, 2.73, 1.80518),
        (-196.521, d8, None),
        (53.811, 3.73, 1.51455),
        (-47.369, 4.94, None),  # 10
        (33.381, 3.18, 1.48749),
        (-23.149, 1.54, 1.65824),
        (-90.2, d13, None),
        (-46.795, 2.25, 1.80518),
        (-15.008, 1.2, 1.75235),  # 15
        (103.858, d16, None),
        (111.698, 0.2, 1.52972),
        (111.698, 3.98, 1.60618),
        (-30.179, 0.1, None),
        (-259.734, 1.2, 1.79791),  # 20
        (21.132, 5.35, 1.48749),
        (-52.28, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106520B2/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
