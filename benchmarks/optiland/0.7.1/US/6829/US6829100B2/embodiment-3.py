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
    1: (2.26, 3.3, 14.95, 9.298934),
    2: (9.72, 3.3, 7.49, 28.17241),
    3: (12.17, 2.2, 6.14, 37.19164),
    4: (14.01, 0.3, 6.2, 42.64135),
    5: (15.99, 0.3, 4.22, 57.06693),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.0528e-05, -1.9227e-07, 0.0),
    11: (0.0, 7.8954e-05, -1.342e-06, 1.2806e-08),
    12: (0.0, -4.969e-06, -1.0601e-06, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-21.073, 1.2, 1.84666),  # 1
        (-30.778, 0.1, None),
        (35.359, 3.1, 1.48749),
        (-37.978, d4, None),
        (-28.159, 1.0, 1.83481),  # 5
        (11.038, 2.8, 1.80518),
        (56.333, d7, None),
        (13.375, 1.2, 1.84666),
        (9.165, 4.2, 1.58636),
        (-23.493, d10, None),  # 10
        (60.02, 2.8, 1.58547),
        (-105.639, 4.92, None),
        (-9.841, 1.31, 1.72916),
        (-149.853, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829100B2/embodiment-3")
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
