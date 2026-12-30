"""Zoom lens, 13 elements, 5.2 to 35 mm, f/3.41 to 5.91. Optiland 0.7.1.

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
    1: (1.174, 10.164, 12.128, 2.688, 2.41, 3.228, 0.663235),
    2: (10.769, 0.569, 0.5, 14.316, 5.15, 0.488, 0.667127),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.94417e-05, -4.97773e-07, 4.02699e-09, -5.50352e-11),
    11: (0.0, -9.62647e-05, 5.51477e-07, -7.04684e-08, 1.55863e-09),
    16: (0.0, -4.7412e-05, 1.07836e-07, -5.65417e-09, 6.42398e-11),
    22: (0.0, 0.000193283, 1.97214e-06, -2.90612e-07, 5.81603e-09),
    24: (0.0, 0.000310126, 3.13472e-06, 8.92131e-07, -3.31098e-08),
    25: (0.0, 0.000154388, 1.44637e-05, 4.02382e-08, -9.54432e-09),
    27: (0.0, 0.000546346, -2.99878e-05, 6.59274e-07, 0.0),
}  # fmt: skip


def rows(d9, d14, d15, d22, d24, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (28.7152, 0.7, 1.92286),  # 1
        (10.6078, 4.3, None),
        (INF, 8.0, 1.883),
        (INF, 8.0, 1.883),
        (INF, 0.1, None),  # 5
        (71.87173, 2.64346, 1.51633),
        (-16.44232, 0.1, None),
        (16.69061, 1.85042, 1.64),
        (70.74017, d9, None),
        (-18.06772, 0.8, 2.0033),  # 10
        (13.70265, 1.3431, None),
        (-8.40441, 0.8, 1.58913),
        (35.84699, 1.37144, 1.92286),
        (-14.82566, d14, None),
        (INF, d15, None),  # 15
        (10.40018, 2.55979, 1.717),
        (695.1936, 4.38175, None),
        (10.62658, 3.0322, 1.618),
        (-8.68306, 0.8, 1.90366),
        (7.41539, 0.47196, None),  # 20
        (7.95016, 2.41954, 1.48749),
        (-28.32715, d22, None),
        (21.13305, 0.8, 1.92286),
        (10.38558, d24, None),
        (20.33524, 3.0, 1.48749),  # 25
        (-11.38514, d26, None),
        (-12.24222, 0.8, 1.7725),
        (-20.52607, 0.37154, None),
        (INF, 0.3, 1.523),
        (INF, 0.1, None),  # 30
        (INF, 0.5, 1.5),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7719773B2/example-1")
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
