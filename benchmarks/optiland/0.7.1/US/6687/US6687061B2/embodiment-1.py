"""Wide-angle lens, 13 elements, 18.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.85  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (INF, 0.666, 5.214),
    2: (154.03, 2.26, 3.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 3.965e-08, -3.151e-08, -6.41e-10, 5.66e-13),
    22: (0.0, 2.824e-05, 1.114e-07, 3.911e-10, 0.0),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (27.803, 1.3, 1.7725),  # 1
        (15.324, 4.882, None),
        (25.892, 1.2, 1.7859),
        (16.668, 0.2, 1.527),
        (13.291, 4.501, None),  # 5
        (30.265, 5.564, 1.60729),
        (-52.597, 1.3, 1.72916),
        (14.017, 6.532, None),
        (44.558, 3.894, 1.68893),
        (-720.528, d10, None),  # 10
        (25.495, 3.856, 1.58144),
        (-26.668, 1.2, 1.8061),
        (54.861, 0.2, None),
        (30.162, 7.0, 1.57501),
        (-30.162, d15, None),  # 15
        (47.873, 5.354, 1.618),
        (-14.435, 0.601, 1.80518),
        (-139.286, 1.497, None),
        (44.022, 1.0, 1.7859),
        (23.527, 1.262, None),  # 20
        (485.677, 2.19, 1.58636),
        (-25.984, 36.401149, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6687061B2/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
