"""Projection zoom lens, 14 elements, 12.4 to 18.5 mm, f/2.56 to 3.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (7.9, 10.19, 6.98, 1.12, 32.099),
    2: (9.53, 4.66, 4.49, 1.91, 37.65),
    3: (9.55, 1.76, 0.8, 2.74, 43.357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.5374e-05, -1.634e-07, 2.4362e-10, -2.3225e-14, -4.7486e-16, 6.2305e-19, -2.8932e-22),
    4: (0.0, 7.8094e-05, -7.5457e-08, -1.4355e-10, 6.7055e-13, 6.1644e-16, -5.9963e-18, 6.7931e-21),
    26: (0.0, -2.5032e-06, -2.7651e-08, 1.2366e-09, -4.6825e-12, 0.0, 0.0, 0.0),
    27: (0.0, 1.7694e-05, 6.0681e-08, -3.1234e-10, 3.4879e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (50.661, 2.0, 1.8042),  # 1
        (26.441, 7.11, None),
        (-42.815, 4.0, 1.53159),
        (-73.861, 3.28, None),
        (82.087, 2.0, 1.92286),  # 5
        (27.439, d6, None),
        (50.904, 7.05, 1.74077),
        (-49.701, 0.3, None),
        (-170.144, 1.5, 1.497),
        (17.939, 6.31, None),  # 10
        (-55.923, 5.66, 1.64769),
        (-15.786, 1.8, 1.7725),
        (-207.884, d13, None),
        (64.599, 4.88, 1.72),
        (-147.036, d15, None),  # 15
        (30.23, 3.19, 1.6935),
        (69.717, 9.82, None),
        (18.812, 4.09, 1.497),
        (-156.901, 0.3, None),
        (INF, d20, None),  # 20
        (335.907, 1.5, 1.834),
        (10.976, 4.44, 1.48749),
        (-269.004, 2.71, None),
        (-13.961, 1.6, 1.8061),
        (-21.675, 0.3, None),  # 25
        (78.896, 4.41, 1.497),
        (-17.491, d27, None),
        (INF, 1.0, 1.5168),
        (INF, 0.0, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10451857B2/example-10")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
