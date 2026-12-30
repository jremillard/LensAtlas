"""Zoom lens, 9 elements, 28.84 to 82.5 mm, f/4.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12, d18
    1: (3.232, 0.615, 13.38, 4.132577),
    2: (2.506, 1.341, 6.687, 23.258436),
    3: (3.094, 0.753, 2.45, 54.901076),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.5716e-06, 1.7822e-08, -2.2029e-09),
}  # fmt: skip


def rows(d2, d8, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-32.658, 1.3, 1.65844),  # 1
        (119.635, d2, None),
        (28.959, 2.802, 1.60342),
        (-193.846, 1.958, None),
        (-17.02, 2.115, 1.834),  # 5
        (-63.355, 0.22, None),
        (159.253, 3.75, 1.51633),
        (-19.431, d8, None),
        (26.696, 5.89, 1.53996),
        (-10.193, 1.2, 1.8061),  # 10
        (-18.823, 0.8, None),
        (INF, d12, None),
        (-41.68, 3.583, 1.59551),
        (-14.813, 1.127, None),
        (-16.38, 1.2, 1.744),  # 15
        (-44.98, 4.517, None),
        (-12.606, 1.8, 1.6968),
        (-65.414, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5483380A/example-2")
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
