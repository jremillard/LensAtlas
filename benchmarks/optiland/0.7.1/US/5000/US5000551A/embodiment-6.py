"""Zoom lens, 13 elements, 36.033 to 103.013 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.7902, 14.2575, 9.1067, 41.41519),
    2: (12.636, 8.17, 7.7378, 51.26097),
    3: (23.3455, 2.159, 7.3778, 59.74878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.808e-06, -1.145e-07, 1.538e-09, -1.336e-11),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (118.343, 1.5, 1.86074),  # 1
        (58.652, 7.3, 1.5186),
        (-122.366, 0.1, None),
        (33.396, 3.8, 1.6968),
        (52.877, d5, None),  # 5
        (85.328, 1.5, 1.67025),
        (13.626, 5.1, None),
        (-24.265, 2.4, 1.80458),
        (-13.985, 1.2, 1.78797),
        (-1196.567, 0.2, None),  # 10
        (31.517, 2.3, 1.80458),
        (70.772, d12, None),
        (47.033, 3.5, 1.5168),
        (-38.87, 0.1, None),
        (20.876, 6.2, 1.50137),  # 15
        (-21.57, 3.0, 1.80384),
        (59.933, d17, None),
        (356.27, 4.5, 1.6172),
        (-22.902, 0.1, None),
        (78.513, 3.3, 1.6516),  # 20
        (-56.099, 2.4, None),
        (-19.489, 1.2, 1.79631),
        (-387.656, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000551A/embodiment-6")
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
