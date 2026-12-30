"""Zoom lens, 13 elements, 4.74 to 46.36 mm, f/2.06 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d21, d24
    1: (0.66, 15.25, 3.68, 3.23),
    2: (14.25, 2.78, 2.69, 7.35),
    3: (19.65, 1.29, 13.67, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.570826, -0.000207321, 1.70493e-06, -2.62012e-07, -8.12818e-09),
    16: (107092.0, 9.23547e-05, 3.99186e-06, -5.54505e-07, 2.19557e-09),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (39.659, 1.1, 1.84666),  # 1
        (23.546, 3.9, 1.59319),
        (159.156, 0.15, None),
        (20.614, 2.92, 1.713),
        (51.116, d5, None),  # 5
        (36.111, 0.7, 1.883),
        (7.101, 1.76, None),
        (15.438, 0.55, 1.883),
        (7.132, 2.9, None),
        (-14.39, 0.55, 1.6968),  # 10
        (-165.778, 0.09, None),
        (16.751, 1.39, 1.92286),
        (-519.915, d13, None),
        (INF, 0.5, None),
        (8.074, 1.63, 1.58313),  # 15
        (-1504.407, 0.22, None),
        (12.968, 1.7, 1.65844),
        (-43.937, 1.04, None),
        (12.9, 0.6, 1.84666),
        (3.757, 1.62, 1.58144),  # 20
        (5.838, d21, None),
        (11.766, 2.51, 1.804),
        (-18.223, 0.6, 1.84666),
        (331.96, d24, None),
        (INF, 0.8, 1.5168),  # 25
        (INF, 1.0, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238037B2/example-5")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
