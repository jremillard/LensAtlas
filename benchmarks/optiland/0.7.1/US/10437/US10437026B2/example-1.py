"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d15, d20
    1: (30.53, 1.85, 12.04, 38.07973),
    2: (9.36, 7.24, 6.64, 51.376356),
    3: (2.64, 11.5, 2.38, 65.899148),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.1497e-05, 3.7742e-09, 2.1846e-11, -9.3974e-15),
}  # fmt: skip


def rows(d6, d11, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (173.629, 1.5, 1.5168),  # 1
        (19.129, 0.3, 1.5539),
        (16.519, 18.0, None),
        (376.908, 1.3, 1.5168),
        (26.093, 3.3, 1.7552),  # 5
        (47.125, d6, None),
        (40.729, 2.2, 1.5168),
        (-50.2, 0.3, None),
        (21.5, 3.9, 1.5168),
        (-44.106, 1.7, 1.7408),  # 10
        (104.215, d11, None),
        (INF, 1.8, None),
        (-53.374, 2.4, 1.8052),
        (-16.56, 0.9, 1.7725),
        (38.304, d15, None),  # 15
        (-113.888, 2.5, 1.5168),
        (-21.331, 0.1, None),
        (41.108, 5.1, 1.5182),
        (-16.154, 1.0, 1.7174),
        (-87.76, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437026B2/example-1")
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
