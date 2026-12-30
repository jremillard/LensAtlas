"""Zoom lens, 20 elements, 71.4 to 196 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d21, d35
    1: (2.0, 29.816, 6.617, 17.113, 58.116075),
    2: (23.001, 15.626, 14.919, 2.0, 58.115606),
    3: (30.816, 2.943, 19.787, 2.0, 58.116411),
}


def rows(d7, d14, d19, d21, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (207.2519, 2.0, 1.85026),  # 1
        (77.5141, 9.5, 1.49782),
        (461.0795, 0.1, None),
        (96.881, 8.0, 1.49782),
        (-2446.3946, 0.1, None),  # 5
        (74.8396, 8.0, 1.603001),
        (635.5296, d7, None),
        (301.7367, 2.2, 1.834807),
        (35.0104, 9.1179, None),
        (-83.605, 2.0, 1.48749),  # 10
        (42.3925, 6.0, 1.84666),
        (647.2222, 4.5999, None),
        (-49.2733, 2.2, 1.603001),
        (-2747.7138, d14, None),
        (350.7655, 2.0, 1.72825),  # 15
        (91.4253, 6.5, 1.603001),
        (-94.5881, 0.1, None),
        (143.9361, 5.5, 1.603001),
        (-132.9507, d19, None),
        (-84.4304, 2.5, 1.754999),  # 20
        (-211.8686, d21, None),
        (INF, 1.0, None),
        (44.5401, 2.0, 1.85026),
        (30.5381, 9.0, 1.603001),
        (-8165.2768, 25.0, None),  # 25
        (-197.5962, 4.0, 1.85026),
        (-34.4924, 2.0, 1.729157),
        (47.2773, 5.0, None),
        (147.5802, 2.0, 1.85026),
        (52.0642, 6.0, 1.49782),  # 30
        (-60.9696, 0.1, None),
        (37.8007, 6.0, 1.49782),
        (394.5473, 5.0, None),
        (-47.6819, 2.0, 1.6393),
        (-113.6656, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8730584B2/table-1")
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
