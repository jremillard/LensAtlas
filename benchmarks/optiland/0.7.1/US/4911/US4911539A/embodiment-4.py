"""Zoom lens, 9 elements, 36 to 78.799 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (5.9243, 10.859509),
    2: (2.6187, 25.429227),
    3: (0.5381, 45.499654),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (16.343, 2.7, 1.6516),  # 1
        (30.263, 1.8, None),
        (-18.779, 1.65, 1.80218),
        (9.787, 4.8, 1.57501),
        (-30.259, 0.5, None),  # 5
        (27.754, 3.7, 1.62041),
        (-10.643, 1.4, 1.86074),
        (-15.594, 3.852, None),
        (134.506, 1.0, 1.66755),
        (-115.821, d10, None),  # 10
        (-45.76, 1.5, 1.79504),
        (-15.977, 1.45, None),
        (-16.241, 0.85, 1.80218),
        (778.318, 3.5, None),
        (-10.384, 0.9, 1.79668),  # 15
        (-24.006, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
