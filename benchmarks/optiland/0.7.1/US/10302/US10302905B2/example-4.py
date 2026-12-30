"""Telephoto lens, 10 elements, 105.025 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d20
    1: (INF, 17.5667, 36.40494),
    2: (3148.0464, 13.91567, 40.05597),
    3: (857.3496, 4.28661, 49.68503),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-0.19, 4.80154e-07, 5.46322e-11),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (65.1262, 10.0, 1.618),  # 1
        (125.8931, 0.1, None),
        (66.3693, 12.0, 1.433852),
        (519.0687, 0.1, None),
        (55.6397, 7.0, 1.433852),  # 5
        (64.6481, 6.2, None),
        (10767.5395, 3.0, 1.57501),
        (39.8759, d8, None),
        (50.7155, 5.0, 1.49782),
        (150.0671, 5.8796, None),  # 10
        (INF, 2.0, None),
        (39.7132, 6.0, 1.755),
        (153.9829, 3.8107, None),
        (-202.5206, 1.4, 1.60342),
        (26.1649, 5.4, None),  # 15
        (-508.7617, 5.0, 1.49782),
        (-44.2478, 4.0, None),
        (-28.0474, 1.6, 1.58144),
        (52.2303, 7.5, 1.883),
        (-41.8041, d20, None),  # 20
        (INF, 2.0, 1.5168),
        (INF, 0.68846, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302905B2/example-4")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
