"""Zoom lens, 13 elements, 35.9981 to 103.0187 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.5844, 14.6271, 9.199, 41.3233),
    2: (12.4303, 8.5396, 7.8301, 51.1822),
    3: (23.1397, 2.5286, 7.4701, 59.7216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.279e-06, -8.209e-08, 6.91e-10, -2.805e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (116.278, 1.5, 1.86074),  # 1
        (58.806, 7.3, 1.5186),
        (-124.613, 0.1, None),
        (33.356, 3.8, 1.6968),
        (52.494, d5, None),  # 5
        (75.327, 1.5, 1.6968),
        (13.051, 5.4, None),
        (-24.719, 1.2, 1.6968),
        (109.615, 0.2, None),
        (29.74, 3.3, 1.80458),  # 10
        (-75.999, 1.2, 1.84042),
        (158.365, d12, None),
        (45.324, 3.2, 1.5168),
        (-38.885, 0.1, None),
        (21.606, 6.2, 1.5186),  # 15
        (-21.375, 3.0, 1.80454),
        (54.807, d17, None),
        (375.899, 4.5, 1.62041),
        (-23.234, 0.1, None),
        (74.386, 3.3, 1.65844),  # 20
        (-56.208, 2.4, None),
        (-20.007, 1.2, 1.80454),
        (-829.763, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000551A/embodiment-1")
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
