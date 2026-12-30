"""Zoom lens, 11 elements, 4.26 to 62.98 mm, f/1.85 to 3.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21
    1: (0.65, 19.8, 5.88, 6.79),
    2: (15.08, 5.38, 2.2, 10.46),
    3: (19.63, 0.82, 8.29, 4.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.906819, 3.08508e-05, -9.43703e-08, 5.8116e-09),
    17: (-0.296495, -0.000168284, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (37.524, 1.15, 1.84666),  # 1
        (20.941, 4.7, 1.60311),
        (991.493, 0.2, None),
        (20.344, 3.09, 1.6968),
        (56.718, d5, None),  # 5
        (43.614, 0.6, 1.883),
        (5.143, 2.38, None),
        (-22.11, 0.6, 1.7725),
        (12.639, 0.52, None),
        (10.317, 1.48, 1.92286),  # 10
        (54.045, d11, None),
        (9.76, 2.37, 1.58313),
        (-114.532, 1.4, None),
        (INF, 2.3, None),
        (50.939, 0.6, 1.84666),  # 15
        (9.313, 0.13, None),
        (10.093, 1.94, 1.58313),
        (-64.391, d18, None),
        (15.566, 1.88, 1.804),
        (-16.628, 0.55, 1.92286),  # 20
        (-46.465, d21, None),
        (INF, 1.0, 1.51633),
        (INF, 1.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390936B2/example-1")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
