"""Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 7.11. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d9
    1: (4.516, 9.084, 10.824055),
    2: (8.026, 5.574, 17.083768),
    3: (11.213, 2.387, 24.45754),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.1487e-06, 7.2698e-09, 8.7214e-11, 0.0),
    7: (0.0, 7.9969e-05, -1.1419e-06, 1.8067e-08, -1.1786e-10),
    8: (0.0, 0.00014016, -5.6948e-07, 5.0224e-09, 0.0),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (14.236, 1.2, 1.84666),  # 1
        (11.204, 0.75, None),
        (11.748, 4.21, 1.56873),
        (32.358, d4, None),
        (INF, 8.16, None),  # 5
        (-151.832, 2.48, 1.6516),
        (-19.67, d7, None),
        (-12.63, 1.6, 1.55232),
        (-92.257, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353160A/example-3")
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
