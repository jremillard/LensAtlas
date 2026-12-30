"""Zoom lens, 7 elements, 30.9 to 87.3 mm, f/4.73 to 12.24. Optiland 0.7.1.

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

POSITIONS = {  # d3, d10, d13
    1: (2.5, 18.26, 5.954129),
    2: (17.418, 1.0, 72.037407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.06032, 0.000141765, -2.34813e-06, 1.73134e-07, -4.13829e-09),
    11: (-0.86622, 1.77658e-05, -1.9692e-07, 0.0, 3.45778e-12),
}  # fmt: skip


def rows(d3, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (14.509, 3.131, 1.72825),  # 1
        (59.407, 1.5, 1.84666),
        (15.421, d3, None),
        (INF, 1.282, None),
        (-9.164, 1.5, 1.8044),  # 5
        (-43.73, 0.25, None),
        (187.747, 2.432, 1.72916),
        (-17.17, 0.2, None),
        (54.599, 2.705, 1.48749),
        (-12.639, d10, None),  # 10
        (-44.826, 2.5, 1.72825),
        (-23.967, 1.5, 1.72916),
        (55.791, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-9")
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
