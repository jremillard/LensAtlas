"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 861.2526  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.645282, -2.41362e-07, 4.63542e-11, -2.32568e-14, 1.53141e-18),
    2: (0.0, -5.72433e-08, 4.94034e-11, -1.96549e-14, 1.69014e-18),
    5: (-5.97814, -5.78769e-06, 2.07267e-09, -6.15447e-13, 1.04525e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (95.758, 19.24, 1.494),  # 1
    (-555.971, 64.82, None),
    (164.598, 13.99, 1.662),
    (-183.745, 49.44, None),
    (-44.594, 3.5, 1.494),  # 5
    (INF, 4.81, 1.4),
    (INF, 9.88, 1.507),
    (-2054.807, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
