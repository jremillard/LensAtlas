"""Zoom lens, 9 elements, 29 to 87.01 mm, f/3.6 to 9.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (3.15, 11.2, 8.4),
    2: (9.71, 5.26, 26.83),
    3: (17.03, 1.5, 57.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 4.8965e-05, -1.3006e-08, 1.1175e-09),
    14: (0.0, 5.1525e-05, 1.276e-07, 1.3519e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-48.225, 1.5, 1.84666),  # 1
        (-124.612, 0.1, None),
        (256.743, 2.44, 1.804),
        (-52.175, d4, None),
        (-17.799, 1.35, 1.83481),  # 5
        (13.751, 3.11, 1.80518),
        (-77.005, 0.35, None),
        (23.599, 4.3, 1.48749),
        (-10.846, 1.5, 1.80518),
        (-38.86, 1.94, None),  # 10
        (66.821, 2.87, 1.7432),
        (-17.568, 0.75, None),
        (INF, d13, None),
        (-78.276, 2.93, 1.58547),
        (-26.737, 3.93, None),  # 15
        (-11.769, 1.4, 1.7725),
        (1905.68, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587841A/embodiment-2")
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
