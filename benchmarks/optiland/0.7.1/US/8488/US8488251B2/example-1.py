"""Zoom lens, 11 elements, 5.09 to 69.01 mm, f/3.4 to 6.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22
    1: (0.85, 20.7, 5.17, 4.64),
    2: (3.93, 14.18, 4.83, 7.02),
    3: (24.38, 2.02, 8.62, 12.62),
    4: (27.26, 2.0, 22.57, 3.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.0294966, -0.000256243, -3.86058e-06, 5.95265e-07, -2.52991e-08),
    14: (-21.4324, 0.000147358, 1.04081e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (44.91, 1.1, 1.80518),  # 1
        (26.922, 3.02, 1.497),
        (213.269, 0.2, None),
        (29.723, 2.42, 1.6968),
        (142.326, d5, None),  # 5
        (597.524, 0.8, 1.883),
        (6.989, 2.95, None),
        (-19.693, 0.65, 1.713),
        (27.817, 1.1, None),
        (17.283, 1.26, 1.94595),  # 10
        (100.561, d11, None),
        (INF, 1.97, None),
        (5.868, 2.6, 1.55332),
        (-22.271, 1.98, None),
        (112.968, 0.7, 1.90366),  # 15
        (4.627, 0.23, None),
        (5.315, 2.2, 1.58144),
        (-599.875, 0.6, None),
        (INF, d19, None),
        (19.791, 2.12, 1.804),  # 20
        (-29.812, 0.7, 1.84666),
        (113.196, d22, None),
        (INF, 0.8, 1.49831),
        (INF, 1.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8488251B2/example-1")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
