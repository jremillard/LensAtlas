"""Projection lens for a television tube, 115.3 mm, F/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d15
    1: (1256.945, 10.01, 62.943),
    2: (1460.981, 9.912, 61.549),
    3: (1597.837, 9.82, 60.828),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -6.9823e-08, -1.5779e-10, 3.5786e-14, -6.6428e-18, -3.8768e-22, 4.4036e-26),
    4: (0.0, -9.0655e-07, 1.2787e-10, -5.6625e-14, -3.3908e-18, 4.9946e-21, -7.4294e-25),
    5: (0.0, -2.21e-06, -2.7678e-10, 2.5345e-14, -6.7425e-18, 2.125e-20, -4.29e-24),
    6: (0.0, -1.2342e-06, -5.8818e-10, 2.0832e-13, -1.4382e-17, 4.5399e-21, -1.2189e-24),
    14: (0.0, 9.2565e-07, -1.9511e-10, 8.0925e-14, -1.9906e-17, -1.0724e-21, 7.4724e-25),
    15: (0.0, 1.2475e-06, 3.6575e-12, -6.6269e-14, 8.209e-17, -3.3044e-20, 5.7284e-24),
    16: (0.0, -1.1479e-06, 1.2418e-09, -7.3658e-13, 3.5451e-16, -1.0642e-19, 1.6094e-23),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (135.4754, 12.0, 1.62409),  # 1
        (277.4563, 11.25064, None),
        (-362.254, 8.95, 1.49354),
        (-10000.0003, 6.23262, None),
        (95.1559, 9.5, 1.49354),  # 5
        (114.6883, d6, None),
        (-183.5783, 5.81, 1.76168),
        (133.0004, 0.0581, None),
        (133.6571, 24.5, 1.64129),
        (-144.8999, 0.29051, None),  # 10
        (101.0721, 24.54, 1.59142),
        (-252.3185, 7.5799, None),
        (INF, 11.96, None),
        (8217.9383, 9.0, 1.49354),
        (1619.345, d15, None),  # 15
        (-56.2553, 4.0, 1.49354),
        (-64.0, 8.7, 1.439),
        (INF, 6.5, 1.539),
        (INF, -0.00836, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5309283A/table-3")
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
