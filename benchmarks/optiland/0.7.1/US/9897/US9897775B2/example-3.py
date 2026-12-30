"""Camera lens, 11 elements, 27.61 to 18.42 mm, f/3.61 to 7.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.92  # no value depends on it

POSITIONS = {  # d19, d22, d24
    1: (1.25, 28.97, 9.0),
    2: (5.29, 24.93, 9.0),
    3: (1.25, 28.97, 10.7),
    4: (5.77, 24.45, 10.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.86062e-05, 1.79931e-07, -2.65838e-08, 3.72478e-10),
    17: (0.0, -5.66043e-05, 7.56951e-09, -2.54878e-09, 3.04982e-11),
    18: (0.0, 8.23502e-05, -1.27811e-07, -1.13965e-09, 3.33358e-11),
    22: (0.0, -2.20684e-06, -3.39497e-09, -8.55126e-10, 6.21437e-12),
}  # fmt: skip


def rows(d19, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (70.574, 0.5, 1.58313),  # 1
        (9.415, 3.6, None),
        (44.653, 1.8, 1.84666),
        (-44.653, 3.13, None),
        (-9.69, 1.0, 1.7725),  # 5
        (-9.672, 0.3, None),
        (-527.293, 0.6, 1.834),
        (24.934, 6.67, None),
        (INF, 1.9, None),
        (INF, 1.43, None),  # 10
        (18.294, 4.87, 1.497),
        (-18.294, 2.82, None),
        (-13.196, 0.65, 1.91082),
        (266.505, 0.15, None),
        (28.12, 4.54, 1.497),  # 15
        (-17.762, 0.15, None),
        (25.437, 4.83, 1.59201),
        (-18.308, -0.26, None),
        (INF, d19, None),
        (74.011, 1.39, 2.1042),  # 20
        (-98.534, 0.4, 1.85135),
        (12.832, d22, None),
        (-19.041, 2.8, 1.48749),
        (-17.213, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9897775B2/example-3")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
