"""Zoom lens, 9 elements, 28.5 to 170.09 mm, f/5.5 to 12.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (2.4, 2.8, 12.27, 8.28559),
    2: (3.68, 2.8, 3.57, 48.43616),
    3: (16.96, 0.2, 4.04, 48.569395),
    4: (17.45, 0.2, 1.74, 87.128946),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.7485e-05, 2.919e-07, -1.8991e-09),
    11: (0.0, 0.00010287, 8.4197e-07, -7.4276e-09),
    14: (0.0, -2.1544e-05, 2.2193e-06, 3.806e-09),
    15: (0.0, -7.7313e-05, 1.5898e-06, 5.8433e-09),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-26.583, 1.0, 1.84666),  # 1
        (-35.184, 0.1, None),
        (31.862, 3.0, 1.48749),
        (-55.024, d4, None),
        (-13.83, 0.8, 1.804),  # 5
        (12.934, 0.18, None),
        (14.339, 2.04, 1.84666),
        (73.745, d8, None),
        (12.207, 1.0, 1.84666),
        (8.628, 3.3, 1.48749),  # 10
        (-32.512, 0.11, None),
        (25.232, 2.44, 1.48749),
        (-21.877, d13, None),
        (-68.065, 3.2, 1.68893),
        (-19.511, 2.93, None),  # 15
        (-9.342, 1.4, 1.72916),
        (423.563, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829106B2/embodiment-2")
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
print(json.dumps(out))
