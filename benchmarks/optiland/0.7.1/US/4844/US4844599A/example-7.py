"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (39.69, 1.1, 37.796079),
    2: (17.45, 8.73, 37.792185),
    3: (2.0, 18.67, 37.807349),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 5.117e-07, -2.6068e-09, 5.6946e-13),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (69.146, 2.0, 1.79952),  # 1
        (25.46, 8.87, None),
        (7165.208, 1.9, 1.7725),
        (129.006, 0.35, None),
        (36.743, 4.33, 1.80518),  # 5
        (66.512, 0.2, 1.58921),
        (66.512, d7, None),
        (38.773, 4.92, 1.7725),
        (-364.554, 2.7, None),
        (25.742, 4.91, 1.7725),  # 10
        (178.517, 1.19, None),
        (-154.655, 5.3, 1.80518),
        (18.497, 5.83, None),
        (215.167, 3.37, 1.58144),
        (-36.431, d15, None),  # 15
        (-71.605, 1.66, 1.60342),
        (-49.094, 0.0, None),
        (-49.094, 1.5, 1.6968),
        (-79.102, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4844599A/example-7")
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
