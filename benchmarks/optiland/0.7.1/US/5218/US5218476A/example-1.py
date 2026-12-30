"""Zoom lens, 12 elements, 28.92 to 77.93 mm, f/3.6 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.0, 10.72, 8.51),
    2: (6.08, 5.2, 27.08),
    3: (11.46, 2.27, 48.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 4.6086379e-05, 8.2005465e-09, 1.018667e-09),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (33.539, 0.19, None),
        (36.02, 6.24, 1.6968),
        (-36.02, 0.1, None),
        (55.774, 2.16, 1.6968),  # 5
        (224.435, d6, None),
        (-19.015, 1.2, 1.83481),
        (11.851, 4.07, 1.80518),
        (-378.015, 0.61, None),
        (-35.419, 1.5, 1.53172),  # 10
        (-29.073, 1.94, None),
        (19.004, 6.7, 1.48749),
        (-11.083, 1.5, 1.80518),
        (-27.707, 0.26, None),
        (167.763, 2.4, 1.58913),  # 15
        (-18.09, d16, None),
        (-131.592, 3.0, 1.80518),
        (-19.663, 0.85, None),
        (-26.777, 1.3, 1.834),
        (1103.452, 3.63, None),  # 20
        (-11.955, 1.4, 1.7725),
        (-125.637, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218476A/example-1")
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
