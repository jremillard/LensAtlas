"""Zoom lens, 13 elements, 18.5 to 53.6 mm, f/3.7 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d18, d23
    1: (29.72, 1.0, 11.32, 45.174344),
    2: (8.84, 9.3, 5.31, 56.501514),
    3: (2.02, 13.87, 1.5, 71.375565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.242e-05, 1.02e-08, 1.0764e-10, 6.2354e-14),
}  # fmt: skip


def rows(d7, d12, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (90.25, 1.9, 1.5168),  # 1
        (16.6, 0.15, 1.5539),
        (13.845, 10.7, None),
        (-170.312, 1.4, 1.5168),
        (55.92, 0.1, None),  # 5
        (33.079, 2.8, 1.8467),
        (56.888, d7, None),
        (42.316, 1.0, 1.6889),
        (17.208, 4.0, 1.5168),
        (-119.089, 0.1, None),  # 10
        (22.273, 2.5, 1.4875),
        (-369.961, d12, None),
        (INF, 1.5, None),
        (-37.195, 2.1, 1.8052),
        (-14.987, 1.0, 1.7725),  # 15
        (51.526, 2.0, None),
        (59.269, 1.5, 1.5168),
        (83.855, d18, None),
        (-82.278, 2.2, 1.7725),
        (-23.946, 0.1, None),  # 20
        (55.755, 4.3, 1.5182),
        (-19.219, 1.0, 1.8052),
        (-68.528, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10437026B2/example-4")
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
