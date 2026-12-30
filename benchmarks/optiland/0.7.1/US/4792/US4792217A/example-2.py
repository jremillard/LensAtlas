"""Projection television lens, 5 lenses, F/1, f = 86.55 mm. Optiland 0.7.1.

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
DISTANCE = 799.83  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.006, -3.284e-07, 3.709e-10, -8.905e-14, 6.715e-18),
    2: (0.0, 1.058e-06, 1.299e-10, -6.536e-14, 1.398e-17),
    3: (0.0, 1.16e-06, -1.04e-09, 5.076e-14, 2.48e-17),
    4: (0.0, 2.732e-08, -8.295e-10, 1.14e-13, 8.41e-18),
    7: (0.0, -2.156e-07, -1.578e-09, 3.169e-13, -6.203e-16),
    8: (0.0, 3.112e-07, -1.221e-09, -1.762e-13, -3.054e-16),
    9: (-1.0, 1.563e-07, -2.777e-09, 1.919e-12, -8.292e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (145.29, 6.172, 1.492),  # 1
    (6004.854, 7.702, None),
    (264.554, 3.744, 1.492),
    (158.424, 27.404, None),
    (72.747, 22.464, 1.519),  # 5
    (-184.443, 23.434, None),
    (241.552, 6.08, 1.492),
    (-925.455, 37.0, None),
    (-32.954, 4.0, 1.491),
    (-47.0, 5.0, 1.438),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
