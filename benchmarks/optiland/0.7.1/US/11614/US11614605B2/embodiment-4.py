"""Infrared lens with four plastic lenses, 4 elements, 3.6 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.92397, -0.0060447, 0.0060354, 0.0012781, -0.0018471, 0.00019184, 6.7456e-05, -2.7689e-07),
    2: (-0.25617, -0.033614, -0.010597, 0.010058, -0.0029441, -0.0006348, -9.8524e-05, 0.00023715),
    4: (-1.2263, -0.038963, 0.047851, -0.12312, 0.13206, -0.089063, 0.032521, -0.0044845),
    5: (2.8172, -0.0090749, -0.024294, 0.0097045, -0.020514, 0.0085069, 0.00024898, -0.00029577),
    6: (-69.096, -0.027624, -0.0076814, 0.054973, -0.10948, 0.085829, -0.032602, 0.0046063),
    7: (-1.0893, 0.089962, -0.096546, 0.09619, -0.074862, 0.034766, -0.0086574, 0.00095165),
    8: (-12.554, -0.056152, -0.0056476, 0.0063783, 0.00049051, -0.00074715, 0.00014279, -8.6941e-06),
    9: (-6.3604, -0.02554, -0.013585, 0.0094179, -0.0027597, 0.00041691, -3.0282e-05, 7.2385e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.872, 0.575, 1.6202),  # 1
    (2.308, 0.404, None),
    (INF, -0.012, None),
    (2.244, 0.448, 1.6202),
    (3.784, 0.982, None),  # 5
    (-3.22, 0.427, 1.6202),
    (-1.62, 0.026, None),
    (1.905, 0.505, 1.6202),
    (1.212, 1.082, None),
    (INF, 0.203, 1.51),  # 10
    (INF, 0.15, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11614605B2/embodiment-4")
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
