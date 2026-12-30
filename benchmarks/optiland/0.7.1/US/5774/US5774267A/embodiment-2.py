"""Zoom lens, 16 elements, 27.517 to 77.5 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d10, d14, d20, d27
    1: (INF, 51.82, 12.167, 5.392, 15.16, 40.245),
    2: (INF, 24.27, 9.167, 13.537, 11.01, 46.214),
    3: (INF, 1.164, 7.058, 34.052, 2.76, 59.246),
    4: (398.916, 56.566, 7.421, 5.392, 15.16, 40.24474),
    5: (419.501, 29.183, 4.254, 13.537, 11.01, 46.214),
    6: (419.419, 7.031, 1.192, 34.052, 2.76, 59.24487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0842, 4.7358e-08, -4.6171e-10, 7.2146e-13, -2.0611e-16),
    17: (-4.946, -2.9044e-06, 1.166e-08, -8.3609e-11, 1.906e-13),
}  # fmt: skip


def rows(d6, d10, d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (91.747, 2.3, 1.603),  # 1
        (37.527, 12.0, None),
        (-224.843, 2.0, 1.6516),
        (41.321, 1.0, None),
        (47.809, 4.4, 1.86074),  # 5
        (83.643, d6, None),
        (63.547, 1.6, 1.86074),
        (36.989, 8.6, 1.5168),
        (-66.654, 1.6, 1.80458),
        (-90.269, d10, None),  # 10
        (109.63, 3.6, 1.62041),
        (346.358, 0.1, None),
        (54.788, 6.0, 1.6968),
        (-1471.913, d14, None),
        (-62.686, 2.2, 1.90265),  # 15
        (-48.003, 1.4, 1.5168),
        (88.52, 2.5, None),
        (-78.612, 1.4, 1.49782),
        (33.201, 2.6, 1.80458),
        (123.9, d20, None),  # 20
        (413.396, 1.4, 1.86074),
        (37.162, 7.3, 1.49782),
        (-50.367, 0.1, None),
        (63.743, 7.0, 1.67025),
        (-70.907, 5.2, None),  # 25
        (-33.164, 2.0, 1.80454),
        (-51.045, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774267A/embodiment-2")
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
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
