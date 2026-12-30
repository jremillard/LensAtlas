"""Zoom lens, 8 elements, 1 to 3 mm, f/2.31 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d17
    1: (2.97523, 0.45285, 0.386283),
    2: (1.29429, 1.37786, 0.386294),
    3: (0.28571, 3.04289, 0.386332),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0244429, 0.00137675, -0.000974011),
    15: (0.0, 0.0642818, -0.00389958, 0.0121589),
}  # fmt: skip


def rows(d5, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (4.3774, 0.1857, 1.90265),  # 1
        (1.4641, 0.4286, None),
        (-5.5518, 0.1571, 1.51454),
        (1.4586, 0.45, 1.86074),
        (4.2009, d5, None),  # 5
        (INF, 0.1429, None),
        (2.1779, 0.3357, 1.90265),
        (69.3972, 0.1571, None),
        (1.6061, 0.4357, 1.66755),
        (-2.14, 0.3214, 1.86074),  # 10
        (1.2866, 0.8, None),
        (2.058, 0.3929, 1.79668),
        (23.2383, d13, None),
        (10.5637, 0.3071, 1.79668),
        (-8.8275, 0.1429, None),  # 15
        (INF, 0.5471, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6124984A/embodiment-3")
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
