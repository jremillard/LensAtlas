"""Zoom lens, 5 elements, 36.05 to 68 mm, f/4.5 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (7.91, 11.3),
    2: (4.69, 23.35),
    3: (2.49, 38.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00037335714, -2.3381363e-06, 0.0),
    3: (0.0, -0.00050000002, 7.8892879e-07, 0.0),
    4: (0.0, -0.00023135254, 2.5132805e-08, 0.0),
    6: (0.0, 4.3305326e-05, 1.0069011e-06, 1.6350554e-09),
    9: (0.0, -2.777027e-05, 7.8884771e-08, 0.0),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (63.664, 1.3, 1.801),  # 1
        (19.256, 2.0, 1.72916),
        (57.63, 3.34, None),
        (92.721, 3.0, 1.51728),
        (-11.731, d5, None),  # 5
        (-29.116, 2.5, 1.58547),
        (-19.623, 4.75, None),
        (-10.0, 1.8, 1.7725),
        (-65.66, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5463499A/example-4")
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
