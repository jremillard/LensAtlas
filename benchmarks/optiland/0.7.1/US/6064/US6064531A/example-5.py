"""Zoom lens, 5 elements, 39.402 to 87.211 mm, f/4.66 to 7.04. Optiland 0.7.1.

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
    1: (4.79207, 16.29675, 10.042155),
    2: (19.06592, 2.0, 44.938729),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 7.8623e-05, 2.0354e-07, 2.9005e-10, 1.9184e-10),
    9: (0.0, 3.2557e-05, 4.1676e-07, -3.9523e-09, 1.263e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (19.0847, 2.6, 1.72916),  # 1
        (65.8892, 1.6368, 1.84666),
        (31.9528, d3, None),
        (INF, 3.1795, None),
        (-8.1925, 1.4736, 1.762),  # 5
        (-11.2501, 0.1, None),
        (-62.539, 3.5, 1.52542),
        (-10.5993, d8, None),
        (-17.6422, 1.9, 1.52542),
        (358.3052, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-5")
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
