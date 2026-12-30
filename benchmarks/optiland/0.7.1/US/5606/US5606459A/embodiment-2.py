"""Zoom lens, 14 elements, 24.704 to 102.003 mm, f/3.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d22, d24
    1: (1.3779, 1.6387, 20.0988, 13.3223, 2.7102, 37.9395),
    2: (13.8507, 5.5477, 7.7744, 8.3786, 4.1303, 62.18338),
    3: (36.5549, 3.5501, 2.8625, 5.4221, 6.0872, 75.58818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.261e-05, -4.342e-09, -6.459e-11, 1.397e-13),
}  # fmt: skip


def rows(d5, d9, d12, d17, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (87.117, 1.3, 1.80458),  # 1
        (54.759, 7.0, 1.5186),
        (INF, 0.1, None),
        (57.233, 3.8, 1.56384),
        (130.143, d5, None),  # 5
        (-785.211, 1.3, 1.78797),
        (15.995, 6.0, None),
        (-206.702, 3.5, 1.60137),
        (-38.849, d9, None),
        (-26.086, 1.3, 1.7481),  # 10
        (25.438, 2.9, 1.80458),
        (-216.355, d12, None),
        (59.344, 3.5, 1.51835),
        (-53.229, 0.1, None),
        (27.608, 7.0, 1.51435),  # 15
        (-26.108, 2.0, 1.80384),
        (121.415, d17, None),
        (44.891, 4.5, 1.5168),
        (-38.478, 2.5, None),
        (128.046, 2.1, 1.79504),  # 20
        (16.039, 7.3, 1.61293),
        (-51.248, d22, None),
        (-18.758, 1.5, 1.77279),
        (-32.036, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5606459A/embodiment-2")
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
