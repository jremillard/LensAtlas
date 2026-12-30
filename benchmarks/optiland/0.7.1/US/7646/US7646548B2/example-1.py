"""Zoom lens, 12 elements, 2.81 to 25.54 mm, f/1.85 to 2.47. Optiland 0.7.1.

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
    1: (0.5, 14.712, 7.418, 1.0, 0.802365),
    2: (7.645, 7.567, 3.944, 4.474, 0.802331),
    3: (13.556, 1.656, 3.666, 4.752, 0.801909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -6.266e-05, -1.1551e-05, 1.0273e-06, -2.4031e-08),
    17: (0.0, -7.8487e-05, 2.092e-06, -9.5471e-08, 2.0499e-09),
    20: (0.0, -0.00021209, -3.4048e-07, 4.3077e-08, -1.2019e-09),
}  # fmt: skip


def rows(d5, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (48.322, 0.7, 1.84666),  # 1
        (18.6766, 3.08, 1.62041),
        (-113.4087, 0.2, None),
        (17.1592, 2.11, 1.7725),
        (60.8291, d5, None),  # 5
        (60.8291, 0.4, 1.883),
        (5.5185, 2.04, None),
        (-7.34, 0.4, 1.835),
        (5.9722, 1.88, 1.92286),
        (-33.2658, d10, None),  # 10
        (-26.7336, 0.6, 1.7725),
        (-33.7334, 1.0, None),
        (INF, 3.12, None),
        (24.6742, 2.2, 1.5168),
        (-7.0293, 0.4, 1.883),  # 15
        (-11.434, d16, None),
        (26.1724, 2.5, 1.48749),
        (-7.8043, 0.4, 1.84666),
        (-11.0764, d19, None),
        (-50.0, 1.24, 1.58913),  # 20
        (-13.4192, 0.4, None),
        (INF, 13.88, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646548B2/example-1")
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
