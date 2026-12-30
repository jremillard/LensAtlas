"""Zoom lens, 13 elements, 5.2 to 35 mm, f/3.39 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d9, d14, d15, d22, d24, d26, d32
    1: (1.30888, 13.77021, 11.76575, 3.57353, 2.67224, 3.55702, -0.005264),
    2: (14.52007, 0.55838, 0.50038, 14.83876, 5.82142, 0.40777, -0.03987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.00372e-05, -5.29555e-07, 5.0962e-09, -6.8425e-11),
    11: (0.0, -4.18732e-05, 8.80211e-07, -8.86591e-08, 2.43942e-09),
    16: (0.0, -4.08532e-05, 5.83588e-08, -6.04882e-09, 6.61854e-11),
    22: (0.0, 0.000102687, -5.99383e-07, -3.0147e-07, 4.04148e-09),
    24: (0.0, 0.000391184, 6.74675e-06, 1.26729e-06, -5.59803e-08),
    25: (0.0, 0.00018446, 1.50591e-05, 2.64295e-07, -1.77378e-08),
    27: (0.0, 0.000714836, -5.38187e-05, 1.24153e-06, 0.0),
}  # fmt: skip


def rows(d9, d14, d15, d22, d24, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (32.03396, 0.69892, 1.92286),  # 1
        (10.76472, 4.30259, None),
        (INF, 8.0, 1.883),
        (INF, 8.0, 1.883),
        (INF, 1.75841, None),  # 5
        (115.94523, 2.93171, 1.51633),
        (-16.97664, 0.09982, None),
        (18.09178, 1.82222, 1.64),
        (47.88622, d9, None),
        (-18.80287, 0.8004, 2.0033),  # 10
        (17.51536, 1.31481, None),
        (-10.84426, 0.8, 1.58913),
        (30.97094, 2.75616, 1.92286),
        (-19.18998, d14, None),
        (INF, d15, None),  # 15
        (10.41903, 2.52085, 1.717),
        (464.64637, 4.42532, None),
        (9.76213, 2.75103, 1.618),
        (-9.30396, 0.8, 1.90366),
        (6.70577, 0.55354, None),  # 20
        (7.658, 2.14226, 1.48749),
        (-40.70216, d22, None),
        (20.37002, 0.79978, 1.92286),
        (9.00942, d24, None),
        (30.29651, 2.99986, 1.48749),  # 25
        (-9.795, d26, None),
        (-12.24779, 0.80451, 1.7725),
        (-16.18715, 0.10004, None),
        (INF, 0.3, 1.523),
        (INF, 0.1, None),  # 30
        (INF, 0.5, 1.5),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7719773B2/example-3")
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
print(json.dumps(out))
