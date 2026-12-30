"""Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d22
    1: (43.78, 3.82, 15.4, 37.0),
    2: (25.96, 7.1, 12.11, 42.36),
    3: (12.76, 12.04, 7.18, 50.01),
    4: (4.9, 16.92, 2.3, 60.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.4974e-05, -2.1336e-09, -1.4338e-10),
    17: (-1.0, -1.5242e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (36.318, 1.6, 1.7725),  # 1
        (16.009, 9.49, None),
        (385.443, 1.5, 1.713),
        (26.268, 2.66, None),
        (42.801, 2.2, 1.52538),  # 5
        (35.253, 4.06, None),
        (99.923, 3.22, 1.80518),
        (-163.364, d8, None),
        (51.556, 2.82, 1.48749),
        (-43.211, 1.44, None),  # 10
        (36.582, 4.61, 1.48749),
        (-23.153, 1.3, 1.64769),
        (-106.046, d13, None),
        (-51.251, 2.37, 1.80518),
        (-16.159, 1.4, 1.762),  # 15
        (98.084, d16, None),
        (116.716, 0.24, 1.52972),
        (116.716, 4.16, 1.62041),
        (-30.88, 0.1, None),
        (-302.393, 1.3, 1.8061),  # 20
        (22.199, 5.69, 1.48749),
        (-51.46, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7106520B2/embodiment-2")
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
