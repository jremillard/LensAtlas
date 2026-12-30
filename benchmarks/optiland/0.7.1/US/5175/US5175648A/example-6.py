"""Zoom lens, 10 elements, 29.06 to 78.21 mm, f/3.25 to 7.73. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19
    1: (10.08, 9.83, 7.991363),
    2: (4.89, 5.6, 22.30087),
    3: (0.6, 3.2, 42.96975),
}

ASPHERES = {  # surface: K, A4, A6
    10: (5.86073, 3.01532e-05, 2.26674e-07),
    14: (1.89614, 5.96754e-05, 4.36089e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-45.277, 1.0, 1.7725),  # 1
        (80.47, 0.2, None),
        (31.031, 1.0, 1.8061),
        (15.493, 1.5, None),
        (18.361, 5.0, 1.6727),  # 5
        (97.232, d6, None),
        (23.297, 3.5, 1.58913),
        (-216.174, 0.3, None),
        (26.423, 1.5, 1.492),
        (31.46, 1.0, None),  # 10
        (80.61, 1.2, 1.72825),
        (15.648, 7.0, 1.51633),
        (-19.76, d13, None),
        (-34.314, 1.5, 1.492),
        (-38.206, 1.26, None),  # 15
        (-1109.687, 5.0, 1.76182),
        (-36.272, 3.4, None),
        (-11.768, 1.2, 1.7725),
        (851.804, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-6")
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
