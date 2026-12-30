"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (32.29, 27.999258),
    2: (14.188, 39.373542),
    3: (2.771, 57.308597),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.3711, 2.7458e-07, 8.9015e-09, -7.1846e-11),
    6: (0.0, -4.4084e-06, -4.3704e-08, 7.5813e-10),
    9: (-0.0018, -0.00015417, -8.6017e-07, -2.1284e-08),
    12: (0.0, -1.8827e-05, -1.3806e-07, 2.1554e-10),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (102.038, 1.8, 1.8061),  # 1
        (15.451, 5.51, None),
        (22.995, 4.1, 1.80518),
        (45.524, d4, None),
        (INF, 1.0, None),  # 5
        (12.575, 5.5, 1.58313),
        (-23.968, 1.5, 1.74077),
        (INF, 7.57, None),
        (-56.836, 1.8, 1.72916),
        (635.461, 4.56, None),  # 10
        (-41.402, 1.8, 1.6968),
        (-56.311, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663836A/embodiment-10")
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
