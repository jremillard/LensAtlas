"""Zoom lens, 2 elements, 29.46 to 36.78 mm. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (2.75, 29.99),
    2: (1.5, 35.25),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (175.53195, -7.4128485e-07, -2.41373e-06, 1.3239e-08),
    2: (-3.950346, 0.0016162511, -4.1115e-06, -5.7203e-10),
    3: (0.353396, -0.00011546089, 0.00012114, -3.0397e-06),
    4: (35.169838, 0.00064312386, 0.00014773, 1.63517e-10),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius, thickness, index."""
    return [
        (91.1709, 1.5, 1.49244),  # 1
        (7.2408, d2, None),
        (4.2297, 3.0, 1.49244),
        (12.6767, d4, None),  # 4
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5552936A/example-1")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
