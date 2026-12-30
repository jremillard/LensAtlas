"""Zoom projection lens for a liquid crystal projector, 9 elements, focal length 0.986 to 1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.049  # no value depends on it

POSITIONS = {  # d6, d8, d16, d20
    1: (0.475, 0.0966, 1.996, -2.13923e-05),
    2: (0.243, 0.156, 2.337, -0.0005370259),
    3: (0.056, 0.207, 2.777, -0.003843744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.5474, 0.1967, 1.5, 0.8929),
}  # fmt: skip


def rows(d6, d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (1.525, 0.065, 1.49018),  # 1
        (0.46, 0.476, None),
        (-0.544, 0.034, 1.5168),
        (1.399, 0.0001, None),
        (1.326, 0.088, 1.70154),  # 5
        (-1.326, d6, None),
        (1.606, 0.072, 1.65844),
        (-2.544, d8, None),
        (-0.991, 0.034, 1.51742),
        (-1.718, 0.382, None),  # 10
        (-3.361, 0.037, 1.84666),
        (2.029, 0.022, None),
        (9.748, 0.083, 1.62041),
        (-1.063, 0.002, None),
        (1.963, 0.07, 1.62299),  # 15
        (-3.454, d16, None),
        (1.367, 0.132, 1.51633),
        (INF, 0.113, None),
        (INF, 0.023, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5867326A/table-ii")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_group1"] = focal_length(build(table[0:6], first=1))
out["f_group2"] = focal_length(build(table[6:8], first=7))
out["f_group3"] = focal_length(build(table[8:16], first=9))
out["f_group4"] = focal_length(build(table[16:18], first=17))
print(json.dumps(out))
