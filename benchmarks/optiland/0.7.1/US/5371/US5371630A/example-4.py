"""Zoom lens, 13 elements, 5 to 60.2 mm, f/1.2 to 1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d13, d29
    1: (0.8, 25.6, 1.17, 4.05),
    2: (18.44, 4.26, 4.87, 4.05),
    3: (23.39, 3.19, 0.99, 4.05),
}


def rows(d5, d11, d13, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (47.986, 1.3, 1.84666),  # 1
        (27.127, 6.83, 1.60311),
        (765.866, 0.1, None),
        (25.85, 4.81, 1.6968),
        (67.734, d5, None),  # 5
        (30.071, 1.0, 1.804),
        (6.429, 4.3, None),
        (-25.071, 1.0, 1.7725),
        (18.029, 0.1, None),
        (12.833, 3.86, 1.84666),  # 10
        (41.059, d11, None),
        (-22.846, 1.0, 1.629),
        (94.284, d13, None),
        (-106.893, 3.35, 1.7725),
        (-14.818, 0.1, None),  # 15
        (22.964, 2.73, 1.7725),
        (-60.808, 1.22, None),
        (-24.397, 1.0, 1.84666),
        (-80.177, 1.2, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 11.85, None),
        (10.065, 2.5, 1.49),
        (-75.67, 0.1, None),
        (23.028, 0.8, 1.84666),
        (7.307, 1.0, None),  # 25
        (13.944, 1.55, 1.7725),
        (-70.581, 1.9, None),
        (INF, 4.7, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5371630A/example-4")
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
