"""Zoom lens, 12 elements, 2.81 to 25.84 mm, f/1.76 to 2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.14  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d23
    1: (0.5, 14.3, 7.68, 1.0, 0.80234),
    2: (7.465, 7.335, 4.087, 4.593, 0.802153),
    3: (13.2, 1.6, 3.61, 5.07, 0.802237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -5.2747e-05, -1.2407e-05, 1.2032e-06, -3.1716e-08),
    17: (0.0, -6.9601e-05, 1.6009e-06, -6.7896e-08, 1.2194e-09),
    20: (0.0, -0.00019629, -1.1175e-06, 6.9309e-08, -1.4446e-09),
}  # fmt: skip


def rows(d5, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (38.3973, 0.7, 1.84666),  # 1
        (18.1212, 3.06, 1.603),
        (-152.9985, 0.2, None),
        (17.183, 2.09, 1.755),
        (61.421, d5, None),  # 5
        (60.5802, 0.4, 1.883),
        (5.4893, 2.0, None),
        (-7.2609, 0.4, 1.835),
        (5.8376, 1.83, 1.92286),
        (-41.6015, d10, None),  # 10
        (-46.0129, 0.6, 1.7725),
        (-54.1124, 1.0, None),
        (INF, 3.6, None),
        (22.4317, 2.26, 1.5168),
        (-7.1997, 0.4, 1.883),  # 15
        (-12.0271, d16, None),
        (38.3138, 2.24, 1.603),
        (-8.9575, 0.4, 1.84666),
        (-14.0066, d19, None),
        (-50.0, 1.24, 1.58913),  # 20
        (-13.6205, 0.4, None),
        (INF, 13.88, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646548B2/example-2")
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
