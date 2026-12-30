"""Wide-angle lens, 20 elements, 11.1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 2.027e-06, -7.383e-10, 4.952e-13, -1.116e-16),
    30: (0.0, -3.296e-07, 2.974e-10, -7.255e-13, -5.266e-16),
    31: (0.0, 4.741e-06, 1.886e-09, 1.23e-12, -3.165e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (122.38, 6.0, 1.834),  # 1
    (89.84, 10.23, None),
    (164.87, 9.95, 1.497),
    (1248.23, 0.1, None),
    (75.23, 3.5, 1.806),  # 5
    (38.6, 10.11, None),
    (82.42, 3.0, 1.773),
    (28.95, 11.81, None),
    (INF, 2.2, 1.773),
    (39.76, 9.07, None),  # 10
    (-166.87, 8.14, 1.648),
    (-31.12, 2.5, 1.773),
    (-221.76, 13.68, None),
    (-76.28, 2.7, 1.808),
    (43.58, 14.47, 1.74),  # 15
    (-90.1, 0.1, None),
    (88.22, 11.15, 1.654),
    (-79.4, 60.76, None),
    (40.83, 6.63, 1.596),
    (-31.64, 3.19, 1.757),  # 20
    (15.71, 6.81, 1.699),
    (67.33, 11.79, None),
    (43.69, 5.74, 1.487),
    (-45.51, 1.8, 1.883),
    (36.68, 10.55, 1.497),  # 25
    (-22.73, 0.1, None),
    (-29.12, 1.9, 1.883),
    (38.72, 7.63, 1.729),
    (-131.39, 0.1, None),
    (118.27, 7.61, 1.583),  # 30
    (-48.77, 0.1, None),
    (238.4, 11.58, 1.497),
    (-37.31, 2.5, None),
    (INF, 43.0, 1.517),
    (INF, 5.0, None),  # 35
    (INF, 23.0, 1.805),
    (INF, 6.51, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8493663B2/example-1")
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
out["f"] = focal_length(lens)
print(json.dumps(out))
