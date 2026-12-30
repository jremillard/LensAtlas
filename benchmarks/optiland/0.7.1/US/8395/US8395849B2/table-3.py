"""Camera lens, 8 elements, 40 mm, f/3.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d12
    1: (INF, 4.5657, 1.0),
    2: (89.041, 6.3762, 17.2114),
    3: (52.485, 5.142, 35.1276),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.5509, -2.151e-05, -1.5098e-07, 7.776e-10, -5.8133e-12),
    6: (0.0, 2.8988e-05, 1.6502e-08, -4.0958e-10, 1.7684e-12),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-68.2689, 2.0, 1.58887),  # 1
        (19.3667, 6.7, None),
        (38.4885, 4.0, 1.651),
        (-400.0451, d4, None),
        (17.9793, 4.0, 1.717),  # 5
        (-21837.618, 0.23, None),
        (23.0087, 2.0, 1.69895),
        (13.1885, 5.16, None),
        (INF, 1.5, None),
        (-66.4939, 0.8, 1.6727),  # 10
        (26.184, 4.28, 1.5168),
        (-19.6382, d12, None),
        (556.8819, 1.7, 1.53996),
        (36.3003, 0.8, None),
        (82.241, 3.0, 1.762),  # 15
        (-250.0, 39.557453, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8395849B2/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
