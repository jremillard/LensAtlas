"""Zoom lens, 9 elements, 5 to 29.98 mm, f/2.8 to 3.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d13, d15, d18, d22
    1: (1.0, 16.078, 3.108, 5.136, 5.328, 2.000154),
    2: (9.218, 7.86, 2.01, 4.621, 6.921, 2.016123),
    3: (15.078, 2.0, 1.0, 5.801, 6.771, 2.019732),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.35466e-10, -4.935e-13, -7.16209e-16, 0.0),
    14: (0.0, -0.00024491, 2.5908e-05, -4.1631e-06, 2.4381e-07),
    18: (0.0, 0.00013331, 1.0955e-06, -1.2837e-07, 4.1802e-09),
}  # fmt: skip


def rows(d6, d12, d13, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (84.461, 1.4, 1.84666),  # 1
        (28.944, 5.7, 1.7),
        (-174.426, 0.15, None),
        (22.21669, 0.0, 1001.0),
        (22.21689, 3.6, 1.72916),  # 5
        (67.268, d6, None),
        (53.855, 0.9, 1.72916),
        (8.6, 3.6, None),
        (-22.077, 0.9, 1.72916),
        (7.546, 0.9, None),  # 10
        (9.06, 2.5, 1.84666),
        (29.6, d12, None),
        (INF, d13, None),
        (11.075, 2.5, 1.48749),
        (-74.788, d15, None),  # 15
        (17.999, 0.9, 1.84666),
        (7.015, 3.3, 1.72916),
        (-21.293, d18, None),
        (INF, 2.0, 1.54771),
        (INF, 1.0, None),  # 20
        (INF, 1.0, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6069743A/example-5")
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
