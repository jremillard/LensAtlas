"""Projection lens, 30 elements, 7.968 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 50
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.9151, 3.2483e-06, -1.099e-09, 5.0907e-13, -3.2583e-17, 0.0),
    36: (0.0, 1.8804e-05, -2.9859e-08, 4.1832e-11, -4.0688e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (111.529, 7.94, 1.70154),  # 1
    (55.57, 16.775, None),
    (97.672, 5.8, 1.834),
    (49.557, 10.199, None),
    (174.445, 9.1, 1.83404),  # 5
    (34.363, 18.076, None),
    (206.002, 2.962, 1.834),
    (46.517, 16.112, None),
    (-32.444, 3.0, 1.84666),
    (-435.36, 9.302, None),  # 10
    (-72.183, 9.036, 1.91082),
    (-50.913, 4.638, None),
    (-282.808, 14.025, 1.90366),
    (-63.78, 0.3, None),
    (116.188, 7.55, 1.834),  # 15
    (401.358, 49.1, None),
    (INF, 50.0, 1.5168),
    (INF, 5.0, None),
    (179.592, 1.8, 1.60342),
    (35.518, 2.716, None),  # 20
    (44.037, 8.476, 1.437),
    (-73.66, 0.3, None),
    (47.439, 7.638, 1.437),
    (-192.323, 6.29, None),
    (166.874, 2.2, 1.8061),  # 25
    (33.455, 7.561, None),
    (65.301, 13.684, 1.437),
    (-30.299, 1.958, None),
    (-34.243, 2.3, 1.8061),
    (-70.531, 0.3, None),  # 30
    (47.808, 13.039, 1.437),
    (-52.077, 4.326, None),
    (-58.926, 2.4, 1.62004),
    (35.191, 9.179, None),
    (238.697, 7.988, 1.80835),  # 35
    (-45.975, 3.0, None),
    (120.12, 4.894, 1.85478),
    (764.46, 3.0, None),
    (52.401, 7.997, 1.80518),
    (688.269, 6.467, None),  # 40
    (INF, 21.04, None),
    (-36.871, 2.739, 1.5168),
    (-40.941, 2.425, None),
    (-36.223, 1.9, 1.8061),
    (173.645, 8.838, None),  # 45
    (-38.807, 7.943, 1.91082),
    (-28.973, 18.665, None),
    (18416.696, 9.563, 1.58913),
    (-48.1, 56.632, None),
    (INF, 13.1, None),  # 50
    (3755.769, 5.744, 1.437),
    (-37.867, 3.161, None),
    (-34.215, 1.7, 1.8061),
    (75.158, 0.719, None),
    (43.737, 8.695, 1.437),  # 55
    (-40.733, 2.042, None),
    (85.858, 5.544, 1.59282),
    (-140.739, 11.85, None),
    (-26.766, 2.3, 1.8061),
    (374.9, 3.086, None),  # 60
    (-550.729, 11.955, 1.55032),
    (-32.757, 0.3, None),
    (265.957, 7.796, 1.80518),
    (-83.521, 45.335, None),
    (INF, 42.0, 1.5168),  # 65
    (INF, 4.0, None),
    (INF, 3.0, 1.48749),
    (INF, 1.5, None),  # 68
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11409191B2/example-3")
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
