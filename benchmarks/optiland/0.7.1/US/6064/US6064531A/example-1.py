"""Zoom lens, 5 elements, 36.119 to 67.454 mm, f/4.66 to 7.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (3.27339, 10.8004, 11.859751),
    2: (12.01227, 2.0, 36.828501),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00013146, 1.6258e-06, -3.674e-08, 7.7579e-10),
    9: (0.0, 7.2761e-05, 4.7153e-07, -6.5433e-09, 3.4156e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (15.0519, 2.6, 1.72916),  # 1
        (42.9565, 1.6368, 1.84666),
        (22.1906, d3, None),
        (INF, 3.5781, None),
        (-7.7012, 1.3226, 1.58144),  # 5
        (-12.4925, 0.1, None),
        (-618.1412, 3.5, 1.52542),
        (-9.4245, d8, None),
        (-14.119, 1.9, 1.52542),
        (-1435.7758, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-1")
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
print(json.dumps(out))
