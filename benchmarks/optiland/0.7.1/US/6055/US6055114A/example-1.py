"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d21, d29, d31
    1: (1.5, 4.6623, 48.9055, 28.7619, 2.9672, 38.000315),
    2: (22.4101, 5.4954, 21.7913, 10.034, 4.3268, 60.739904),
    3: (40.679, 5.4954, 9.6248, 2.457, 5.0384, 68.143502),
    4: (47.9809, 12.3558, 1.75, 1.0, 4.3105, 69.404424),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (4.5228, 1.23744e-06, -7.80256e-10, 4.36329e-13, -9.00276e-15),
    22: (1.3824, -5.0092e-06, -2.89371e-09, 1.16663e-12, -9.00276e-15),
}  # fmt: skip


def rows(d6, d11, d14, d21, d29, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (161.8062, 1.5, 1.84666),  # 1
        (76.7425, 1.0, None),
        (76.9182, 9.9, 1.62041),
        (-1133.1769, 0.1, None),
        (70.9581, 6.7, 1.6935),  # 5
        (253.4789, d6, None),
        (1674.5951, 1.2, 1.81474),
        (30.435, 7.75, None),
        (-200.8124, 0.9, 1.835),
        (41.4244, 5.7, 1.84666),  # 10
        (-168.3388, d11, None),
        (-52.68, 1.0, 1.67003),
        (42.4871, 3.8, 1.84666),
        (169.594, d14, None),
        (INF, 0.7, None),  # 15
        (61.5342, 4.9, 1.49782),
        (-197.1872, 0.1, None),
        (64.2715, 5.0, 1.49782),
        (-193.6733, 1.3, None),
        (-87.4033, 0.8, 1.834),  # 20
        (-6013.1438, d21, None),
        (66.9795, 4.3, 1.6968),
        (-153.7929, 9.2, None),
        (78.6865, 9.1, 1.49782),
        (-41.1071, 0.1, None),  # 25
        (-160.5423, 1.0, 1.82027),
        (31.3268, 6.45, None),
        (110.2877, 4.7, 1.71736),
        (-70.1805, d29, None),
        (-38.0379, 1.0, 1.835),  # 30
        (-59.036, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6055114A/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
