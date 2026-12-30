"""Zoom lens, 10 elements, 21.5 to 34.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (23.84, 39.54),
    2: (1.84, 52.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.088e-05, 1.798e-08, 3.644e-11, 2.63e-13),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (84.326, 2.4, 1.79668),  # 1
        (20.368, 4.35, None),
        (31.281, 2.0, 1.49823),
        (21.508, 4.0, None),
        (61.688, 2.0, 1.79668),  # 5
        (26.543, 5.64, None),
        (33.66, 3.0, 1.72825),
        (312.886, d8, None),
        (64.509, 1.8, 1.6727),
        (-92.241, 1.0, None),  # 10
        (INF, 2.0, None),
        (29.037, 4.5, 1.6223),
        (-19.72, 4.5, 1.79886),
        (-61.925, 2.11, None),
        (-44.877, 7.0, 1.80518),  # 15
        (27.045, 2.0, None),
        (-62.708, 3.5, 1.50137),
        (-20.201, 0.4, None),
        (-135.756, 2.8, 1.62299),
        (-29.338, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4540249A/embodiment-7")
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
print(json.dumps(out))
