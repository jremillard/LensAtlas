"""Zoom lens, 13 elements, 13 to 65 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.65  # no value depends on it

POSITIONS = {  # d5, d11, d13, d28
    1: (1.45, 58.12, 2.0, 0.0),
    2: (33.49, 19.66, 8.42, 0.0),
    3: (51.92, 7.45, 2.21, 0.0),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (151.158, 2.0, 1.84666),  # 1
        (74.166, 10.65, 1.62041),
        (-2128.924, 0.15, None),
        (74.515, 7.22, 1.7725),
        (232.291, d5, None),  # 5
        (129.555, 1.8, 1.804),
        (18.82, 8.58, None),
        (-72.695, 1.5, 1.7725),
        (60.596, 0.77, None),
        (36.112, 7.0, 1.84666),  # 10
        (1176.891, d11, None),
        (-32.277, 1.8, 1.60311),
        (-71.012, d13, None),
        (INF, 1.85, None),
        (84.665, 4.01, 1.84666),  # 15
        (-47.999, 0.68, None),
        (-33.976, 1.8, 1.8044),
        (36.37, 1.14, None),
        (103.966, 5.08, 1.62041),
        (-49.834, 17.87, None),  # 20
        (56.361, 7.29, 1.48749),
        (-39.626, 0.1, None),
        (56.308, 2.0, 1.84666),
        (23.872, 2.87, None),
        (28.101, 6.53, 1.62041),  # 25
        (-94.625, 18.5, None),
        (INF, 46.2, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5889619A/embodiment-4")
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
