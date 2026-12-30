"""Zoom lens, 21 elements, 18.4 to 264.21 mm, f/3.5 to 6.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d27, d35
    1: (2.058, 30.539, 7.717, 38.685126),
    2: (39.047, 11.868, 3.529, 75.561807),
    3: (68.462, 1.055, 2.329, 97.162977),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.56725e-06, -7.65747e-09, -2.26456e-11, 1.23747e-13),
    24: (0.0, 7.89296e-06, 9.60742e-09, 3.69345e-11, -7.34306e-13),
    28: (0.0, -3.19107e-05, -5.55382e-09, -3.27936e-11, 3.69412e-13),
}  # fmt: skip


def rows(d5, d14, d27, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (94.3524, 1.5, 1.84666),  # 1
        (66.4807, 8.0, 1.497),
        (-1326.8193, 0.2, None),
        (72.3127, 4.5, 1.618),
        (180.4067, d5, None),  # 5
        (90.3327, 0.2, 1.5146),
        (83.8997, 1.2, 1.804),
        (14.845, 6.4, None),
        (-34.8049, 1.0, 1.804),
        (47.2288, 0.8, None),  # 10
        (34.7194, 4.8, 1.84666),
        (-33.6597, 1.2, None),
        (-25.046, 1.0, 1.883),
        (-207.5416, d14, None),
        (INF, 1.0, None),  # 15
        (37.3663, 1.0, 1.84666),
        (26.4946, 4.0, 1.48749),
        (-1075.5953, 0.2, None),
        (32.6392, 3.2918, 1.48749),
        (-111.6338, 0.2, None),  # 20
        (25.7859, 4.144, 1.497),
        (3099.5581, 1.0, 1.834),
        (76.3793, 2.7717, None),
        (-56.3646, 0.2, 1.5361),
        (-56.3646, 1.0, 1.7725),  # 25
        (33.9463, 2.2, 1.8081),
        (68.76, d27, None),
        (46.2651, 0.2, 1.5146),
        (46.2651, 4.0, 1.48749),
        (-30.1602, 0.2, None),  # 30
        (146.4471, 4.0, 1.48749),
        (-31.1609, 1.0, 1.804),
        (50.4511, 1.2, None),
        (92.7722, 4.0, 1.48749),
        (-43.2518, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8238038B2/lens-table-1")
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
