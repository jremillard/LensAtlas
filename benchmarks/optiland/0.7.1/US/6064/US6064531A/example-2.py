"""Zoom lens, 5 elements, 36.166 to 67.496 mm, f/4.662 to 7.041. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (3.19434, 10.83792, 11.864502),
    2: (11.97963, 2.0, 36.679665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00011626, 1.1199e-06, -1.8065e-08, 4.5837e-10),
    9: (0.0, 7.4813e-05, 5.3824e-07, -7.3038e-09, 3.5522e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (14.7086, 2.6, 1.72916),  # 1
        (38.5965, 1.6368, 1.84666),
        (21.3065, d3, None),
        (INF, 3.4559, None),
        (-7.0618, 1.3249, 1.58423),  # 5
        (-9.848, 0.1, None),
        (-94.0367, 3.5, 1.52542),
        (-9.7318, d8, None),
        (-14.7512, 1.9, 1.52542),
        (455.8349, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-2")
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
print(json.dumps(out))
