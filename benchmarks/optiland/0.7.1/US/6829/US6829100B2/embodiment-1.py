"""Zoom lens, 8 elements, 39 to 138 mm, f/5.8 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14
    1: (2.7, 3.5, 14.61, 9.082208),
    2: (7.5, 3.5, 7.88, 28.93486),
    3: (11.4, 3.0, 5.91, 38.63338),
    4: (15.0, 0.5, 5.93, 41.81179),
    5: (16.5, 0.5, 4.2, 56.1428),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.777e-05, -2.2882e-07, 0.0),
    11: (0.0, 8.1605e-05, -1.5678e-06, 1.4854e-08),
    12: (0.0, -1.4505e-05, -1.133e-06, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-20.934, 1.2, 1.84666),  # 1
        (-30.388, 0.1, None),
        (35.358, 3.1, 1.48749),
        (-37.768, d4, None),
        (-28.24, 1.0, 1.83481),  # 5
        (12.194, 2.8, 1.80436),
        (59.853, d7, None),
        (13.723, 1.2, 1.84666),
        (9.658, 4.2, 1.58636),
        (-23.562, d10, None),  # 10
        (75.872, 2.8, 1.58547),
        (-74.976, 4.6, None),
        (-9.783, 1.75, 1.72785),
        (-236.364, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829100B2/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
