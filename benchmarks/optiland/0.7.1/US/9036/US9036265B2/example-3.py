"""Zoom lens, 24 elements, 307.5 to 585 mm, f/5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 30
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d25
    1: (18.39, 47.25, 17.06),
    2: (37.89, 1.0, 43.81),
}


def rows(d8, d18, d25):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (145.014, 11.48, 1.48749),  # 1
        (-1333.836, 0.3, None),
        (180.986, 3.55, 1.90366),
        (97.49, 1.07, None),
        (105.938, 9.71, 1.43387),  # 5
        (450.929, 0.6, None),
        (118.185, 9.1, 1.497),
        (750.636, d8, None),
        (174.712, 7.53, 1.90366),
        (-204.573, 2.3, 1.6968),  # 10
        (99.246, 2.65, None),
        (249.936, 2.1, 1.6968),
        (50.981, 7.19, 1.90366),
        (240.231, 1.46, None),
        (5349.687, 2.0, 1.83481),  # 15
        (66.245, 9.53, None),
        (-72.103, 1.95, 1.83481),
        (-321.471, d18, None),
        (560.513, 4.95, 1.497),
        (-166.896, 0.15, None),  # 20
        (142.101, 5.23, 1.497),
        (-627.922, 0.15, None),
        (120.487, 2.2, 1.90366),
        (67.178, 6.47, 1.497),
        (-4634.016, d25, None),  # 25
        (-180.13, 2.0, 1.76182),
        (-226.825, 0.2, None),
        (58.729, 4.35, 1.51633),
        (85.121, 55.1, None),
        (INF, 19.72, None),  # 30
        (127.332, 3.73, 1.8061),
        (-127.332, 1.55, 1.51633),
        (63.359, 1.43, None),
        (-192.972, 1.5, 1.755),
        (65.062, 5.54, None),  # 35
        (63.797, 3.47, 1.57099),
        (-69.738, 0.15, None),
        (71.251, 3.86, 1.51633),
        (286.976, 1.57, None),
        (-62.222, 1.6, 1.91082),  # 40
        (247.077, 41.72, None),
        (86.326, 5.44, 1.6398),
        (-128.802, 2.0, 1.91082),
        (2392.47, 75.7, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9036265B2/example-3")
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
print(json.dumps(out))
