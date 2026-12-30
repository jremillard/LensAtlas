"""Zoom lens for digital cameras, 10 elements, 7.069 to 20.856 mm, f/1.98 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.35  # no value depends on it

POSITIONS = {  # d2, d7, d13, d18, d20
    1: (0.45, 38.2, 2.64, 0.9, 1.0),
    2: (24.91, 13.74, 1.91, 1.65, 1.0),
    3: (36.64, 2.0, 1.6, 1.97, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -9.98638e-06, -1.21268e-05, 8.25389e-07, -2.0878e-08),
    17: (0.0, -0.000472256, 9.60287e-06, -3.15343e-07, 0.0),
}  # fmt: skip


def rows(d2, d7, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (51.569, 7.76, 1.48749),  # 1
        (-2083.247, d2, None),
        (68.007, 0.89, 1.84666),
        (18.068, 7.79, None),
        (-36.034, 0.79, 1.48749),  # 5
        (22.94, 4.0, 1.84666),
        (218.61, d7, None),
        (INF, 1.47, None),
        (13.091, 1.23, 1.58913),
        (46.788, 0.1, None),  # 10
        (5.835, 1.51, 1.7725),
        (8.105, 1.07, 1.84666),
        (4.552, d13, None),
        (7.932, 3.0, 1.7725),
        (2101.786, 1.53, 1.62004),  # 15
        (5.824, 2.72, None),
        (6.644, 2.65, 1.48749),
        (-47.833, d18, None),
        (INF, 3.23, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510008B1/embodiment-5")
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
