"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (36.207, 34.6),
    2: (15.388, 45.7),
    3: (2.258, 63.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.3202, 1.1404e-06, 4.8004e-09, -4.8534e-11),
    8: (0.0, -1.1014e-05, -5.4627e-08, 1.6032e-09),
    11: (0.0155, -0.00012821, -7.9347e-07, -2.1236e-08),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (106.284, 1.8, 1.834),  # 1
        (17.355, 6.85, None),
        (26.658, 3.8, 1.84666),
        (50.879, d4, None),
        (12.187, 3.0, 1.497),  # 5
        (53.19, 1.4, None),
        (INF, 1.0, None),
        (26.721, 5.07, 1.56384),
        (-48.109, 1.5, 1.7552),
        (63.692, 3.45, None),  # 10
        (-23.361, 1.8, 1.72916),
        (-53.602, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-15")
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
