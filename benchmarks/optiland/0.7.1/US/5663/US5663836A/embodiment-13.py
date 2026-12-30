"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (30.264, 25.494161),
    2: (13.921, 35.613054),
    3: (3.614, 51.567137),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.0975, -5.5651e-06, 2.9336e-09, -1.5492e-10, 0.0),
    6: (0.0, -2.548e-05, -1.2811e-07, -1.1762e-09, -6.9714e-12),
    11: (0.0242, -5.1143e-05, -2.017e-07, 4.4978e-09, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (138.82, 1.8, 1.83481),  # 1
        (17.227, 5.81, None),
        (24.972, 3.8, 1.80518),
        (49.739, d4, None),
        (INF, 1.0, None),  # 5
        (11.413, 6.35, 1.51633),
        (-24.42, 1.5, 1.80518),
        (1760.52, 6.06, None),
        (23.054, 3.29, 1.59551),
        (-23.127, 2.18, None),  # 10
        (-10.739, 1.8, 1.804),
        (185.993, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-13")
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
print(json.dumps(out))
