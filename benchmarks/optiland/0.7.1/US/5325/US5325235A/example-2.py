"""Zoom lens, 4 elements, 36.22 to 57.89 mm, f/5.79 to 8.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (3.9163, 12.2975, 13.60836),
    2: (7.033, 9.1808, 21.92371),
    3: (9.7085, 6.5053, 32.290228),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00019078, 1.6506e-06, 4.6318e-08, 6.0451e-10),
    8: (0.0, 7.4661e-05, 1.8561e-07, 8.3045e-10, 0.0),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (12.7195, 1.909, 1.43875),  # 1
        (22.8635, d2, None),
        (INF, 2.011, None),
        (-8.5139, 1.058, 1.7847),
        (-20.9242, 0.8, None),  # 5
        (45.7467, 2.704, 1.57309),
        (-8.7756, d7, None),
        (-13.1353, 1.799, 1.56873),
        (-214.1752, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325235A/example-2")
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
