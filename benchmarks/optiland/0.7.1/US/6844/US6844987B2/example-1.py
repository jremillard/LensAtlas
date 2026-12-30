"""Zoom lens, 6 elements, 24.7 to 48.5 mm, f/4.5 to 5.75. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11
    1: (6.57, 7.058123),
    2: (3.28, 17.047331),
    3: (0.99, 30.696136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.094724, -0.00011894, 1.9759e-06, -7.8997e-08, 7.0939e-09, -1.3976e-10),
    4: (-1.51134, 0.0001747, 1.1643e-06, 9.9565e-08, 3.6439e-09, -8.2077e-11),
    8: (1.3154, 3.3866e-05, 2.1413e-06, -3.7834e-08, 3.4864e-10, -1.6897e-12),
    9: (-0.119213, -8.0904e-05, 1.8057e-06, -6.5394e-08, 9.3279e-10, -7.8828e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-27.598, 0.9, 1.72825),  # 1
        (12.388, 0.15, None),
        (10.683, 3.0, 1.6841),
        (-29.152, 3.3, None),
        (-166.352, 1.0, 1.84666),  # 5
        (16.913, 3.6, 1.72342),
        (-11.383, d7, None),
        (-39.993, 3.1, 1.5247),
        (-24.276, 4.15, None),
        (-8.94, 1.3, 1.8042),  # 10
        (-41.979, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844987B2/example-1")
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
