"""Zoom lens, 4 elements, 25.57 to 49.22 mm, f/8 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (12.69, 7.27),
    2: (5.05, 36.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 3.7184e-05, 1.2695e-06, -1.813e-08, -3.8821e-11, 1.3043e-12, 8.2291e-15),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-10.69, 2.46, 1.813),  # 1
        (-14.49, 1.0, None),
        (17.82, 7.68, 1.489),
        (-13.06, d4, None),
        (-6.93, 1.5, 1.493),  # 5
        (-8.11, 0.1, None),
        (-17.67, 0.5, 1.697),
        (-203.84, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5428480A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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
radius, thickness, index = table[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (table[1][0], 0.0, None)], first=1))
radius, thickness, index = table[2]
out["element_2"] = focal_length(build([(radius, thickness, index), (table[3][0], 0.0, None)], first=3))
radius, thickness, index = table[4]
out["element_3"] = focal_length(build([(radius, thickness, index), (table[5][0], 0.0, None)], first=5))
radius, thickness, index = table[6]
out["element_4"] = focal_length(build([(radius, thickness, index), (table[7][0], 0.0, None)], first=7))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
