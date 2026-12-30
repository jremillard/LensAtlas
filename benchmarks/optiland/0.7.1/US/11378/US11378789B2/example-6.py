"""Zoom lens, 20 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d27, d34, d38
    1: (1.521, 62.155, 3.012, 16.469, 54.023194),
    2: (41.085, 22.591, 5.214, 14.267, 54.022613),
    3: (62.676, 1.0, 3.012, 16.469, 54.023705),
}


def rows(d5, d13, d27, d34, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (305.688, 2.0, 2.001),  # 1
        (150.562, 7.637, 1.49782),
        (-305.688, 0.388, None),
        (98.919, 5.711, 1.59319),
        (337.701, d5, None),  # 5
        (63.626, 1.8, 1.83481),
        (35.642, 8.122, None),
        (-178.975, 1.8, 1.83481),
        (122.68, 0.1, None),
        (56.817, 5.606, 1.84666),  # 10
        (-368.672, 2.05, None),
        (-83.616, 1.8, 1.83481),
        (439.879, d13, None),
        (54.063, 5.535, 1.83481),
        (1523.725, 3.217, None),  # 15
        (35.572, 5.147, 1.49782),
        (94.772, 2.445, None),
        (INF, 4.024, None),
        (542.012, 1.8, 1.84666),
        (30.977, 6.028, None),  # 20
        (-163.351, 1.5, 1.84666),
        (551.731, 2.964, 1.83481),
        (-101.378, 0.1, None),
        (78.695, 2.796, 1.83481),
        (384.076, 1.5, None),  # 25
        (42.639, 3.374, 1.83481),
        (125.042, d27, None),
        (-112.803, 1.8, 1.84666),
        (-133.884, 1.5, None),
        (-123.796, 1.2, 1.85026),  # 30
        (39.851, 3.871, None),
        (67.564, 5.41, 1.84666),
        (-29.747, 1.2, 1.62588),
        (47.523, d34, None),
        (101.685, 7.81, 1.618),  # 35
        (-33.877, 0.1, None),
        (-36.492, 1.8, 1.85026),
        (-90.596, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11378789B2/example-6")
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
