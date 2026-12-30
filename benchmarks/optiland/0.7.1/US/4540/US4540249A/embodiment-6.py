"""Zoom lens, 11 elements, 21.5 to 34.5 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d22
    1: (26.53, 39.3),
    2: (4.52, 52.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.956e-05, 1.5e-08, 2.614e-11, 2.83e-13),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (76.298, 2.4, 1.79668),  # 1
        (20.705, 4.35, None),
        (31.59, 2.0, 1.49823),
        (21.102, 4.0, None),
        (48.496, 2.0, 1.79668),  # 5
        (24.91, 5.58, None),
        (30.883, 3.0, 1.72825),
        (124.59, d8, None),
        (63.647, 1.8, 1.6727),
        (-84.941, 1.0, None),  # 10
        (INF, 2.0, None),
        (28.866, 4.5, 1.6223),
        (-18.391, 1.0, 1.79668),
        (33.24, 0.1, None),
        (24.396, 3.5, 1.54739),  # 15
        (-38.669, 1.78, None),
        (-44.091, 7.0, 1.80518),
        (26.739, 2.0, None),
        (-69.572, 3.5, 1.50137),
        (-19.213, 0.4, None),  # 20
        (183.998, 2.8, 1.62041),
        (-53.387, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4540249A/embodiment-6")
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
