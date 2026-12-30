"""Zoom lens, 17 elements, 35.989 to 102 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d21, d31
    1: (2.806, 15.732, 12.607, 38.0),
    2: (14.757, 8.124, 8.264, 46.853),
    3: (25.543, 1.007, 4.595, 53.956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (13.43, 3.417e-06, 1.153e-09, -2.617e-11, 1.721e-13),
    30: (-23.32, -2.269e-06, 5.027e-09, -4.432e-11, 1.145e-13),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (117.645, 2.5, 1.84666),  # 1
        (59.517, 10.5, 1.64),
        (-376.387, 0.1, None),
        (37.183, 6.0, 1.64),
        (59.992, d5, None),  # 5
        (87.405, 1.5, 1.713),
        (19.864, 6.75, None),
        (-32.164, 1.6, 1.84042),
        (21.087, 4.1, 1.64831),
        (81.007, 0.1, None),  # 10
        (46.411, 6.5, 1.80458),
        (-25.3, 0.3, None),
        (-23.516, 1.6, 1.90265),
        (-138.684, d14, None),
        (INF, 1.0, None),  # 15
        (67.493, 10.0, 1.5168),
        (-23.192, 1.6, 1.79631),
        (-65.46, 0.1, None),
        (46.891, 9.0, 1.5168),
        (-37.923, 1.6, 1.90265),  # 20
        (-117.581, d21, None),
        (88.737, 11.0, 1.713),
        (-26.113, 2.0, 1.79631),
        (-52.107, 0.0, None),
        (INF, 0.1, None),  # 25
        (35.965, 6.0, 1.62041),
        (7948.096, 5.0, None),
        (-49.252, 2.0, 1.84042),
        (38.984, 4.0, None),
        (79.307, 3.6, 1.5168),  # 30
        (-817.793, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5517361A/table-1")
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
