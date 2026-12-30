"""Zoom lens, 10 elements, 45 mm, f/3.7 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (14.29, 17.210466),
    2: (9.2, 30.028619),
    3: (2.04, 62.081411),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 1.489e-05, 3.057e-08, 1.462e-10),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (72.601, 2.0, 1.58939),  # 1
        (18.757, 6.43, None),
        (184.923, 2.6, 1.49),
        (-740.971, 2.19, None),
        (46.445, 2.9, 1.57999),  # 5
        (96.021, 6.36, None),
        (19.788, 3.0, 1.66487),
        (26.141, 9.02, None),
        (INF, 1.5, None),
        (33.215, 3.44, 1.51633),  # 10
        (-31.886, 1.4, 1.80518),
        (700.056, 1.0, None),
        (-312.703, 2.2, 1.73077),
        (-31.528, d14, None),
        (-108.171, 3.8, 1.62101),  # 15
        (-24.16, 1.0, None),
        (-36.266, 1.6, 1.78),
        (-116.511, 4.73, None),
        (-18.318, 2.0, 1.7725),
        (-75.376, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6212018B1/embodiment-3")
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
