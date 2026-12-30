"""Projection lens, 7 elements, 100 mm, f/1.1. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.217151, -2.08279e-07, -2.32426e-11, -6.73328e-15, -4.10774e-18),
    2: (0.0002561, 1.54313e-07, 5.00183e-12, -4.5628e-15, -3.63887e-19),
    3: (0.0026903, 2.38347e-07, -9.12015e-11, 5.46568e-14, -3.68011e-18),
    4: (0.0194803, -1.4612e-07, -5.43556e-12, 9.5048e-15, 1.27981e-18),
    11: (-0.0135108, 8.36018e-07, -9.6864e-11, 3.42831e-13, -2.38327e-16),
    12: (-0.00758191, 9.41042e-07, -5e-10, 1.02137e-12, -4.45e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (178.42, 6.43, 1.49217),  # 1
    (428.57, 35.19, None),
    (-96.43, 5.71, 1.49217),
    (-95.664, 13.33, None),
    (394.3, 22.64, 1.59143),  # 5
    (-72.15, 2.5, 1.72311),
    (-642.64, 1.5, None),
    (69.686, 20.29, 1.59143),
    (-751.86, 24.04, None),
    (636.07, 5.0, 1.49217),  # 10
    (-587.77, 31.97, None),
    (-39.477, 3.0, 1.49217),
    (INF, 3.76, None),
    (INF, 12.19, 1.54),
    (INF, 0.4862702, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976525A/embodiment-1")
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
