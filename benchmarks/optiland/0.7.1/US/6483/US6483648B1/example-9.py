"""Zoom lens, 13 elements, 14.778 to 150.6 mm, f/3.64 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.74  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d24
    1: (1.2, 23.4, 2.451, 19.769, 35.808103),
    2: (21.921, 7.912, 10.698, 13.712, 50.477842),
    3: (35.0, 1.122, 36.234, 1.9, 56.546477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.2395e-05, 6.5047e-09, 1.623e-10, 0.0),
    8: (0.0, -1.2587e-05, -6.5323e-08, -1.2827e-09, 1.1688e-11),
    15: (0.0, -2.8214e-05, -3.8761e-08, 3.6238e-10, -2.8253e-12),
    17: (0.0, 0.0, 3.7342e-08, -7.492e-10, 3.622e-12),
    23: (0.0, -5.8598e-06, -1.1898e-08, -1.0512e-10, -8.2744e-14),
    24: (0.0, 8.6207e-06, -8.5201e-09, -1.4232e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (94.424, 1.5, 1.84666),  # 1
        (47.356, 7.922, 1.60311),
        (-742.088, 0.1, None),
        (40.057, 6.758, 1.497),
        (162.073, d5, None),  # 5
        (159.491, 0.85, 1.7725),
        (15.691, 5.378, None),
        (-32.417, 0.85, 1.801),
        (24.145, 0.1, None),
        (24.714, 4.7, 1.84666),  # 10
        (-22.131, 0.386, None),
        (-19.147, 0.8, 1.741),
        (103.786, d13, None),
        (INF, 0.85, None),
        (20.649, 3.985, 1.48749),  # 15
        (-27.135, d16, None),
        (-40.322, 0.8, 1.84666),
        (-47.342, 0.8, 1.6968),
        (104.936, d19, None),
        (32.117, 6.314, 1.497),  # 20
        (-33.356, 0.7, 1.80518),
        (-188.199, 0.1, None),
        (70.676, 3.245, 1.60311),
        (-51.964, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-9")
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
