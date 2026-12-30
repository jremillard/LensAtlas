"""Zoom lens, 12 elements, 36.2 to 77.2 mm, f/2.9 to 4.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d17, d23
    1: (4.5, 12.623, 8.295045),
    2: (15.315, 7.026, 18.006442),
    3: (20.235, 2.0, 34.692545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.5788e-05, 1.8165e-07, 2.0219e-10, 6.2863e-12),
}  # fmt: skip


def rows(d5, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 2.2, 1.78472),  # 1
        (85.519, 3.7, 1.58913),
        (2436.379, 0.2, None),
        (35.92, 4.5, 1.56873),
        (574.778, d5, None),  # 5
        (-49.356, 1.1, 1.72916),
        (18.495, 2.027, None),
        (24.76, 2.5, 1.80518),
        (-151.234, 2.0, None),
        (INF, 2.0, None),  # 10
        (-567.531, 4.0, 1.53172),
        (-27.759, 1.432, None),
        (-19.077, 1.6, 1.80518),
        (58.976, 5.08, 1.60311),
        (-19.015, 0.2, None),  # 15
        (-242.238, 4.285, 1.617),
        (-20.359, d17, None),
        (-61.608, 3.2, 1.71736),
        (-26.124, 1.731, None),
        (-34.091, 1.8, 1.72916),  # 20
        (-340.771, 4.004, None),
        (-21.489, 2.1, 1.6968),
        (912.716, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5267084A/example-3")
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
