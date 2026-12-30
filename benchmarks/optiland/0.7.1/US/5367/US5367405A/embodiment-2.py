"""Projection television lens with 9 lenses, for several screen sizes, f = 138.81 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d11, d13
    1: (3351.0, 22.67, 42.33, 21.64),
    2: (8542.5, 22.31, 44.53, 16.19),
    3: (1716.3, 23.2, 38.14, 31.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.01588, -4.078e-07, 1.892e-11, -7.2468e-15, 6.952e-19),
    2: (0.0, -2.0298e-07, 8.163e-11, -8.227e-15, 3.8429e-20),
    3: (0.0, 1.3638e-06, -1.2895e-10, 1.5985e-14, -3.1051e-19),
    4: (0.0, 1.0636e-06, -1.7036e-10, 1.6651e-14, 3.3942e-19),
    12: (0.0, 5.2807e-08, -1.9257e-11, -8.1485e-15, -4.4677e-19),
    13: (0.0, 2.7273e-07, -4.2436e-11, 6.745e-15, -2.9272e-18),
    14: (0.0, -8.833e-07, 1.1959e-10, -2.0161e-15, 1.0666e-18),
    15: (0.0, -8.8643e-07, 3.0367e-11, 4.3705e-14, -1.2237e-17),
    16: (0.0, -3.1512e-07, 7.5582e-11, 3.762e-14, -1.0525e-17),
}  # fmt: skip


def rows(d2, d11, d13):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (288.62, 9.0, 1.4935),  # 1
        (INF, d2, None),
        (-103.01, 8.0, 1.4935),
        (-148.37, 18.42, None),
        (154.26, 32.5, 1.5914),  # 5
        (-173.26, 6.0, 1.8126),
        (INF, 0.9, None),
        (1629.2, 12.26, 1.5914),
        (-250.99, 1.0, None),
        (156.13, 14.5, 1.4935),  # 10
        (2439.2, d11, None),
        (2986.5, 6.0, 1.4935),
        (797.35, d13, None),
        (-162.39, 6.0, 1.4935),
        (-137.47, 21.81, None),  # 15
        (-61.96, 4.0, 1.4935),
        (-157.5, 8.0, 1.4335),
        (INF, 6.5, 1.571),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5367405A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
