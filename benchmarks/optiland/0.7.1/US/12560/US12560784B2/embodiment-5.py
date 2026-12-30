"""Wide projection lens, 60.7 degrees half field, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.38  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d9, d33
    1: (10900.0, 13.521, 20.881, 2.844, 15.128),
    2: (1450.0, 13.775, 21.359, 2.112, 15.128),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-9.778, 0.000313999, -2.60295e-06, 6.22622e-08, -3.32841e-09, 6.25208e-11, -1.1869e-12, 3.67034e-14, -2.01958e-16, -1.67819e-17, 3.93865e-19, -3.34928e-21, 1.00736e-23, 0.0, 0.0),
    2: (-100.0, 0.000270566, 7.38868e-06, -8.18659e-08, -2.49448e-09, -7.29705e-11, 4.34518e-12, -1.56396e-13, 4.0974e-15, -5.097e-17, 2.11578e-19, 1.11805e-23, 2.56762e-24, 0.0, 0.0),
    18: (-16.228, 0.0, 4.67542e-05, 0.0, -5.58071e-07, 0.0, 1.42005e-09, 0.0, 1.86501e-12, 0.0, -2.59878e-14, 0.0, 2.76945e-17, 0.0, 3.10888e-20),
    19: (0.0, 0.0, 0.000119021, 0.0, -7.83004e-07, 0.0, 1.86419e-09, 0.0, 5.5255e-12, 0.0, -3.4353e-14, 0.0, -1.43094e-17, 0.0, -2.04785e-30),
}  # fmt: skip


def rows(d4, d6, d9, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (-29.011, 5.0, 1.5312),  # 1
        (-70.875, 17.779, None),
        (48.497, 2.2, 1.7292),
        (25.386, d4, None),
        (242.442, 1.8, 2.001),  # 5
        (19.366, d6, None),
        (-152.549, 1.5, 1.7292),
        (33.587, 6.5, 1.7618),
        (-89.211, d9, None),
        (49.655, 8.081, 1.7408),  # 10
        (-24.544, 1.5, 1.9229),
        (62.765, 6.2, 1.6727),
        (-32.915, 14.77, None),
        (INF, 0.894, None),
        (-48.8, 1.0, 1.9004),  # 15
        (14.44, 5.384, 1.8697),
        (-64.985, 1.3, None),
        (-30.756, 1.5, 1.9515),
        (-60.415, 0.2, None),
        (42.102, 6.0, 1.5163),  # 20
        (-25.0, 1.5, 1.9004),
        (177.303, 0.5, None),
        (84.819, 6.938, 1.4875),
        (-22.79, 0.1, None),
        (-53.681, 1.2, 2.0007),  # 25
        (38.03, 8.6, 1.4875),
        (-31.043, 0.2, None),
        (-1132.273, 4.603, 1.497),
        (-47.659, 0.2, None),
        (113.148, 9.4, 1.497),  # 30
        (-34.806, 2.0, None),
        (INF, 39.6, 1.5168),
        (INF, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12560784B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
