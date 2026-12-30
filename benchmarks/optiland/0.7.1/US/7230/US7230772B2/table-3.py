"""Zoom lens, 15 elements, 12.30 to 34.50 mm, f/3.6 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d8, d14, d20, d27
    1: (34.57, 2.2, 7.7, 37.903295),
    2: (13.91, 6.34, 6.28, 45.762649),
    3: (2.5, 16.33, 2.2, 57.81296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.4359e-05, 2.0991e-08, -2.3627e-11, -7.2657e-15),
    6: (0.0, 2.0405e-05, -1.1869e-07, 3.9686e-10, -7.1209e-13),
    22: (0.0, 9.7953e-06, 3.6036e-08, -3.437e-10, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (82.699, 1.5, 1.804),  # 1
        (26.405, 3.24, None),
        (50.0, 1.5, 1.70885),
        (22.384, 12.23, None),
        (-1373.625, 1.8, 1.6),  # 5
        (35.996, 1.6, None),
        (40.052, 3.0, 1.84697),
        (93.006, d8, None),
        (49.975, 1.0, 1.80518),
        (33.006, 2.72, 1.48749),  # 10
        (528.516, 0.1, None),
        (22.025, 3.64, 1.516),
        (-17.554, 1.0, 1.76469),
        (-35.253, d14, None),
        (INF, 1.5, None),  # 15
        (-27.88, 2.4, 1.84014),
        (-11.234, 1.0, 1.7725),
        (26.935, 0.0, None),
        (24.347, 1.9, 1.60839),
        (103.507, d20, None),  # 20
        (139.405, 4.18, 1.56907),
        (-16.041, 0.1, None),
        (-21.792, 4.48, 1.48749),
        (-11.77, 1.0, 1.80518),
        (-30.176, 0.1, None),  # 25
        (377.351, 2.74, 1.67447),
        (-46.476, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230772B2/table-3")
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
