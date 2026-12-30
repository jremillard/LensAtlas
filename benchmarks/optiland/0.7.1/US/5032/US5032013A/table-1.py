"""Zoom lens, 13 elements, 36.023 to 103.01 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d17, d23
    1: (1.7742, 14.484, 9.1067, 41.41761),
    2: (8.858, 10.4575, 8.2271, 47.74756),
    3: (12.6201, 8.3965, 7.7378, 51.26924),
    4: (15.755, 6.7194, 7.5315, 54.04888),
    5: (19.6173, 4.5965, 7.3166, 57.21668),
    6: (23.3295, 2.3855, 7.3778, 59.77599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.914e-06, -9.12e-08, 7.857e-10, -3.257e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (118.343, 1.5, 1.86074),  # 1
        (58.652, 7.3, 1.5186),
        (-122.366, 0.1, None),
        (33.396, 3.8, 1.6968),
        (52.876, d5, None),  # 5
        (75.599, 1.5, 1.6968),
        (12.95, 5.1, None),
        (-23.991, 1.2, 1.6968),
        (119.072, 0.2, None),
        (29.764, 3.3, 1.80458),  # 10
        (-72.192, 1.2, 1.84042),
        (176.707, d12, None),
        (47.033, 3.5, 1.5168),
        (-38.87, 0.1, None),
        (20.876, 6.2, 1.50137),  # 15
        (-21.57, 3.0, 1.80384),
        (59.932, d17, None),
        (356.27, 4.5, 1.6172),
        (-22.902, 0.1, None),
        (78.513, 3.3, 1.6516),  # 20
        (-56.099, 2.4, None),
        (-19.489, 1.2, 1.79631),
        (-387.662, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5032013A/table-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
