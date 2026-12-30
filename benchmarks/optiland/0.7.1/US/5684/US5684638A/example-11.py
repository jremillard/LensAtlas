"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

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
    1: (16.994, 8.073173),
    2: (8.269, 32.550307),
    3: (2.964, 73.673316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 5.3869e-05, 3.2534e-07, 1.6012e-10, 2.722e-11),
    8: (0.0, 6.8181e-05, 2.4774e-07, 6.3202e-09, -1.4888e-11),
    9: (0.0, 3.1685e-05, 2.5345e-07, 1.265e-09, 4.2031e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (110.087, 2.0, 1.741),  # 1
        (34.689, 4.3, None),
        (41.615, 6.7, 1.7552),
        (19.649, 0.9, None),
        (24.048, 6.6, 1.62041),  # 5
        (-16.299, 1.0, None),
        (INF, d7, None),
        (-94.32, 3.0, 1.58423),
        (-40.187, 5.0, None),
        (-12.623, 1.8, 1.72916),  # 10
        (-59.388, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-11")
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
