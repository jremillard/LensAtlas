"""Zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.82  # no value depends on it

POSITIONS = {  # d5, d15, d22, d32
    1: (2.25, 13.59, 7.37, 37.347428),
    2: (13.39, 5.88, 3.04, 49.322457),
    3: (24.98, 1.0, 1.0, 62.404921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.0, 2.35434e-05, -3.61352e-08, 3.41749e-11, 1.60056e-13, -8.80277e-17),
    27: (-1.0, 3.09658e-05, 9.09172e-09, 2.01951e-12, 1.2571e-13, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (248.293, 1.5, 1.84666),  # 1
        (77.442, 6.35, 1.7725),
        (828.406, 0.15, None),
        (45.449, 5.21, 1.7725),
        (110.351, d5, None),  # 5
        (113.927, 0.2, 1.5342),
        (56.745, 0.9, 1.883),
        (14.097, 7.45, None),
        (-69.99, 1.0, 1.883),
        (40.222, 0.3, None),  # 10
        (32.926, 4.5, 1.68893),
        (-45.389, 2.2, None),
        (-17.971, 0.9, 1.6968),
        (45.827, 2.91, 1.84666),
        (-80.002, d15, None),  # 15
        (INF, 1.5, None),
        (46.571, 4.71, 1.67003),
        (-39.402, 0.2, None),
        (30.784, 3.77, 1.497),
        (428.374, 2.65, None),  # 20
        (-34.23, 1.0, 1.883),
        (100.0, d22, None),
        (32.526, 6.3, 1.497),
        (-37.54, 1.03, None),
        (-840.729, 2.0, 1.84666),  # 25
        (80.0, 0.3, 1.5342),
        (368.156, 2.14, None),
        (-61.84, 0.9, 1.90366),
        (43.876, 5.79, 1.48749),
        (-42.016, 1.0, None),  # 30
        (220.022, 4.1, 1.744),
        (-35.281, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8446680B2/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
