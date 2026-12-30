"""Zoom lens, 5 elements, 31.8852 to 60.626 mm, f/4.7 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11
    1: (12.023, 7.4323),
    2: (6.6477, 21.2242),
    3: (3.2833, 37.6376),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00015067, -6.6572e-07, -3.153e-08, 2.0483e-10),
    8: (0.0, 4.7425e-05, -7.0025e-07, 2.0154e-08, -1.2378e-10),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-31.5999, 1.25, 1.7552),  # 1
        (-52.0091, 0.13, None),
        (24.7192, 2.5, 1.58518),
        (21.1132, 3.75, None),
        (71.6442, 3.75, 1.5168),  # 5
        (-11.5045, 0.5, None),
        (INF, d7, None),
        (-23.9283, 2.5, 1.58518),
        (-19.0291, 5.0, None),
        (-11.5227, 1.5, 1.72),  # 10
        (-50.8983, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5796527A/embodiment-1")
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
