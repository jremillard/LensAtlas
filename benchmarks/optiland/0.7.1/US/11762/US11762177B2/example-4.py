"""Zoom lens, 18 elements, 3.79 to 100.1 mm, f/1.65 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.19  # no value depends on it

POSITIONS = {  # d7, d15, d16, d27, d30, d33
    1: (0.51, 41.29, 14.83, 2.47, 2.04, 4.774603),
    2: (33.15, 8.65, 1.38, 13.37, 4.59, 4.761814),
    3: (40.31, 1.49, 1.4, 12.58, 5.36, 4.761745),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-1.09202, 8.62055e-05, 5.68802e-07, 3.66096e-09),
    20: (0.0, 0.000171421, 6.36796e-09, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (424.243, 1.6, 1.83481),  # 1
        (42.516, 7.1, 1.497),
        (-182.391, 0.15, None),
        (52.351, 4.32, 1.497),
        (-846.871, 0.1, None),  # 5
        (41.596, 4.21, 1.497),
        (423.668, d7, None),
        (3297.222, 0.8, 1.83481),
        (8.561, 3.13, None),
        (-217.35, 0.6, 1.804),  # 10
        (19.307, 2.09, None),
        (-20.635, 0.6, 1.7725),
        (-394.183, 0.61, None),
        (27.108, 1.71, 1.95906),
        (-120.993, d15, None),  # 15
        (INF, d16, None),
        (13.593, 4.84, 1.497),
        (60.413, 4.79, None),
        (11.131, 5.11, 1.497),
        (-77.966, 1.3, None),  # 20
        (-27.087, 0.7, 1.83481),
        (12.82, 0.58, None),
        (19.758, 0.6, 1.804),
        (9.271, 4.6, 1.497),
        (-22.94, 4.65, None),  # 25
        (20.225, 3.45, 1.497),
        (-17.173, d27, None),
        (76.447, 0.97, 1.95906),
        (-52.835, 0.4, 1.90525),
        (7.945, d30, None),  # 30
        (10.585, 0.6, 1.84666),
        (7.201, 3.92, 1.71999),
        (-26.454, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11762177B2/example-4")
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
