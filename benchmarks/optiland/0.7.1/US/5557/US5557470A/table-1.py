"""Zoom lens, 14 elements, 36.0001 to 103.1251 mm, f/3.59 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d15, d24
    1: (2.4977, 16.1129, 6.1968, 41.776),
    2: (14.1939, 9.483, 3.4099, 51.8087),
    3: (23.5059, 3.7588, 1.9262, 59.9252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.224e-06, -4.205e-08, 2.705e-10, -1.013e-12),
}  # fmt: skip


def rows(d5, d12, d15, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (216.25, 2.125, 1.86074),  # 1
        (70.316, 7.5, 1.5168),
        (-120.301, 0.125, None),
        (41.828, 4.625, 1.7481),
        (97.101, d5, None),  # 5
        (42.108, 1.5, 1.67025),
        (13.749, 5.5, None),
        (-24.966, 1.25, 1.7481),
        (26.588, 2.625, 1.86074),
        (127.623, 0.125, None),  # 10
        (27.724, 1.875, 1.80458),
        (40.214, d12, None),
        (36.425, 5.5, 1.51835),
        (-16.625, 1.25, 1.80384),
        (-35.229, d15, None),  # 15
        (19.626, 6.125, 1.50137),
        (-35.873, 3.0, 1.79631),
        (41.528, 5.125, None),
        (97.121, 4.875, 1.65844),
        (-27.372, 0.125, None),  # 20
        (83.032, 3.375, 1.62041),
        (-83.032, 3.25, None),
        (-17.675, 1.25, 1.79631),
        (-74.453, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557470A/table-1")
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
