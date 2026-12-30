"""Zoom lens, 5 elements, 35 to 90 mm, f/5.6 to 9.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (27.72, 49.4),
    2: (11.696, 67.1),
    3: (1.685, 95.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.2761, -1.9169e-05, -1.2866e-08, -5.247e-10, 0.0),
    6: (-0.054, 5.7808e-06, 1.0384e-07, 4.9381e-10, 8.0171e-12),
    9: (0.6587, -9.1883e-05, -4.4647e-07, -1.4988e-08, 1.1064e-10),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (215.02, 1.83, 1.804),  # 1
        (17.159, 6.77, None),
        (27.092, 3.0, 1.76182),
        (58.392, d4, None),
        (INF, 1.0, None),  # 5
        (13.465, 7.52, 1.56873),
        (-17.694, 1.5, 1.63636),
        (114.779, 4.71, None),
        (-45.604, 1.88, 1.7725),
        (-127.683, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-4")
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
