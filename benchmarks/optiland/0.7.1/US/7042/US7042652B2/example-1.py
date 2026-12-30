"""Zoom lens, 8 elements, 6.3 to 17.96 mm, f/2.85 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (16.407, 5.634, 1.254764),
    2: (7.386, 11.475, 1.25536),
    3: (2.04, 21.34, 1.25703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00044744945, -1.1591475e-05, 1.1216973e-07, 7.6497065e-11),
    2: (0.0, -6.47812e-05, -1.0092577e-05, -7.326179e-07, 0.0),
    6: (0.0, -0.00041852051, -2.7252435e-06, -4.2991635e-07, 8.0492163e-09),
    12: (0.0, -0.00073806365, -2.5886647e-05, -2.0251834e-06, 0.0),
    13: (0.0, -0.00045229979, -2.3849633e-05, -1.3301782e-06, 0.0),
    14: (0.0, -0.00020237701, 2.0784626e-06, -4.6895795e-08, 0.0),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-30.0, 1.8, 1.53048),  # 1
        (5.697, 3.2, None),
        (10.514, 2.4, 1.84666),
        (16.914, d4, None),
        (INF, 0.4, None),  # 5
        (7.9, 2.74, 1.53048),
        (-31.432, 1.0, None),
        (57.218, 1.795, 1.835),
        (-5.982, 0.01, 1.514),
        (-5.982, 1.5, 1.6727),  # 10
        (6.5, 1.5, None),
        (10.319, 1.8, 1.53048),
        (51.261, d13, None),
        (20.473, 2.6, 1.53048),
        (-22.367, 1.96, None),  # 15
        (INF, 0.5, 1.54426),
        (INF, 1.0, None),
        (INF, 0.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042652B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
