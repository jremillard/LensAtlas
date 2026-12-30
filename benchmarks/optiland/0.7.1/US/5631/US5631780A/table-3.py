"""Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.42. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d4, d19
    1: (INF, 4.3792, 38.0585),
    2: (718.3334, 3.5144, 38.9286),
    3: (165.0567, 0.8728, 41.6509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.2674, -7.2667e-06, -7.077e-08, 2.6496e-10, -1.1454e-12),
    15: (1.9826, 2.1325e-05, 3.6943e-08, -1.7325e-11, 6.6039e-14),
}  # fmt: skip


def rows(d4, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (60.5552, 2.0, 1.77279),  # 1
        (26.0329, 10.0, None),
        (143.5939, 4.0, 1.80384),
        (-547.582, d4, None),
        (33.7966, 1.7, 1.6935),  # 5
        (19.7272, 5.9, None),
        (58.5958, 14.0, 1.5168),
        (43.8608, 0.1, None),
        (29.9451, 9.2, 1.79631),
        (-51.9722, 0.1, None),  # 10
        (1599.6127, 1.5, 1.5186),
        (45.2198, 11.25, None),
        (-16.6289, 1.5, 1.86074),
        (46.1684, 7.0, 1.79631),
        (-34.7946, 0.1, None),  # 15
        (-348.5554, 6.0, 1.79668),
        (-30.465, 0.05, None),
        (-58.4044, 4.6, 1.7481),
        (-28.392, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5631780A/table-3")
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
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
