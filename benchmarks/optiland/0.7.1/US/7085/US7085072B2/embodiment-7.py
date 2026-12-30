"""Zoom lens, 7 elements, 3.333 to 7.7641 mm, f/2.8 to 3.9293. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d12, d14, d18
    1: (0.85, 7.24461, 4.06009, 0.85, 0.5),
    2: (1.38531, 3.6807, 5.8313, 2.10737, 0.5),
    3: (0.85, 0.85, 4.34776, 6.95693, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0010584, -4.4786e-06, -1.7925e-07, 7.6439e-09),
    4: (0.0, 0.00013994, 8.8418e-05, 6.4611e-06, 0.0),
    6: (0.0, 0.00061311, 2.2561e-05, 1.5375e-06, 0.0),
    8: (0.0, -0.00043056, -2.4122e-05, 1.3567e-06, 0.0),
    10: (0.0, -0.002114, -0.00014321, -3.1103e-05, 0.0),
    12: (0.0, 0.0017698, -7.412e-05, -4.2967e-06, 0.0),
    14: (0.0, -0.00053803, -1.3411e-05, 2.6546e-07, 0.0),
}  # fmt: skip


def rows(d3, d6, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-9.05, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, d3, None),
        (-4.1, 0.7, 1.5225),
        (7.15, 1.12, 1.7552),  # 5
        (-48.26, d6, None),
        (INF, 0.0, None),
        (3.97, 3.11, 1.4875),
        (-16.84, 0.1, None),
        (6.81, 1.26, 1.6204),  # 10
        (-5.19, 0.79, 1.6668),
        (5.46, d12, None),
        (11.96, 1.17, 1.4875),
        (-22.2, d14, None),
        (INF, 1.44, 1.5477),  # 15
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-7")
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
