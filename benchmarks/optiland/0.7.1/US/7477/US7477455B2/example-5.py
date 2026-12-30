"""Zoom lens, 9 elements, 5.06 to 24.3 mm, f/3.36 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.43, 11.99, 2.66, 2.71),
    2: (5.33, 4.58, 7.64, 3.0),
    3: (13.57, 0.93, 8.73, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.93208e-05, -1.11693e-08, -1.68839e-10, 9.94445e-13),
    5: (0.0, 0.000405289, -8.84007e-06, 8.54036e-08, -2.0454e-10),
    6: (0.0, 9.46895e-05, 9.2099e-06, -8.64039e-07, 1.28491e-08),
    12: (0.0, -0.000522276, 1.55432e-05, 8.36001e-06, 3.7432e-08),
    13: (0.0, 0.00153945, 5.76387e-05, 2.35812e-05, -6.11313e-07),
    17: (0.0, 1.37155e-05, 1.33248e-05, -3.08849e-07, 1.47288e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (83.788, 0.8, 2.0017),  # 1
        (34.783, 0.1, None),
        (22.85, 3.33, 1.76802),
        (-53.24, d4, None),
        (-24.829, 0.8, 1.83481),  # 5
        (12.385, 1.9, None),
        (317.724, 0.63, 1.883),
        (7.629, 0.91, None),
        (10.715, 2.7, 1.92286),
        (173.867, d10, None),  # 10
        (INF, 0.1, None),
        (4.629, 2.7, 1.58913),
        (-16.679, 0.1, None),
        (5.533, 1.35, 1.58913),
        (17.899, 0.8, 2.00069),  # 15
        (3.306, d16, None),
        (18.1, 2.07, 1.7433),
        (-25.967, d18, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477455B2/example-5")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
