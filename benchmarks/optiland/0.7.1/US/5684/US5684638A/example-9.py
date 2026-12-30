"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (5.119, 14.525, 7.816847),
    2: (4.749, 7.344, 29.811888),
    3: (4.039, 3.001, 66.413267),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.9112e-05, -1.1599e-07, -8.279e-12, -3.1108e-12),
    3: (0.0, -1.629e-05, -1.466e-07, -2.5472e-09, 1.6873e-11),
    7: (0.0, 4.7629e-05, 3.7829e-07, 7.3249e-10, 0.0),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (31.344, 2.0, 1.7725),  # 1
        (23.958, d2, None),
        (51.914, 5.6, 1.801),
        (17.029, 8.7, 1.58913),
        (-15.013, 1.0, None),  # 5
        (INF, d6, None),
        (-31.038, 3.0, 1.58423),
        (-20.007, 4.1, None),
        (-11.175, 1.8, 1.72916),
        (-59.914, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-9")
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
