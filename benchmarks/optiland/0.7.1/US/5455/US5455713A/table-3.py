"""Projection lens for a television tube, 119.1 mm, F/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1379.227  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.3652e-07, -4.4531e-11, 5.4941e-15, 3.7264e-19, -3.7508e-22, 5.7601e-26),
    2: (0.0, 5.5034e-07, -5.8945e-12, -6.4833e-15, 5.7314e-18, -1.5632e-21, 1.626e-25),
    11: (0.0, 1.2099e-06, -9.9835e-11, -2.2009e-14, 1.7607e-19, 8.0463e-22, -1.5432e-25),
    12: (0.0, 1.408e-06, -2.7101e-11, -4.6786e-14, 9.4502e-18, -1.8109e-21, -1.0423e-26),
    13: (0.0, -1.1307e-06, 6.5998e-10, -1.7435e-13, -1.8313e-17, 2.0247e-20, -3.1834e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-105.5751, 8.37, 1.49354),  # 1
    (-672.309, 0.5, None),
    (146.2882, 31.28, 1.66152),
    (-146.2882, 10.94176, None),
    (-177.6879, 6.27, 1.76168),  # 5
    (159.6634, 0.077, None),
    (160.7283, 20.82, 1.64129),
    (-275.5658, 0.2, None),
    (104.2756, 31.11, 1.51872),
    (-203.4184, 7.927, None),  # 10
    (-130.6706, 9.41, 1.49354),
    (-171.7183, 75.09294, None),
    (-60.3931, 5.0, 1.49354),
    (-64.0, 6.0, 1.439),
    (INF, 11.0, 1.537),  # 15
    (INF, -0.00323, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5455713A/table-3")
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
print(json.dumps(out))
