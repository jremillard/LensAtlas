"""Zoom lens, 5 elements, 39.14 to 87.301 mm, f/4.63 to 7.21. Optiland 0.7.1.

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
    1: (4.0, 17.15, 8.832858),
    2: (12.717, 8.42, 23.429843),
    3: (19.382, 1.2, 44.251861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00043537, -7.1921e-06, -3.9969e-07, 0.0),
    8: (0.6339, 8.62e-05, 6.0057e-06, -3.1004e-07, 8.583e-09),
    9: (0.0903, 5.9736e-05, 1.2568e-06, -1.1661e-08, 5.3122e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (19.3675, 3.5, 1.72916),  # 1
        (73.3237, 1.5, 1.84666),
        (32.3602, d3, None),
        (INF, 2.0, None),
        (-11.2363, 1.5, 1.58144),  # 5
        (-14.0144, 0.3, None),
        (-22.6853, 3.8, 1.34),
        (-7.6659, d8, None),
        (-13.3235, 1.8, 1.34),
        (84.8594, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236522B1/example-2")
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
