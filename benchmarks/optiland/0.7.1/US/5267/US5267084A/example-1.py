"""Zoom lens, 12 elements, 36 to 68.2 mm, f/2.88 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d24
    1: (4.6, 11.341, 7.077015),
    2: (14.803, 6.164, 16.094597),
    3: (23.671, 1.614, 27.53537),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 2.7011e-05, 5.3504e-09, 1.0223e-09, -3.5508e-12),
}  # fmt: skip


def rows(d6, d18, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-800.0, 2.4, 1.68893),  # 1
        (61.241, 0.255, None),
        (66.83, 4.6, 1.60311),
        (1601.373, 0.2, None),
        (47.535, 4.5, 1.6583),  # 5
        (2166.091, d6, None),
        (-53.803, 1.3, 1.7725),
        (18.861, 0.75, None),
        (22.986, 4.916, 1.80518),
        (-773.166, 1.5, None),  # 10
        (INF, 4.552, None),
        (55.93, 5.0, 1.58913),
        (-29.993, 1.6, None),
        (-20.326, 2.312, 1.78472),
        (64.526, 5.494, 1.6968),  # 15
        (-20.043, 0.2, None),
        (-156.451, 3.011, 1.60311),
        (-32.017, d18, None),
        (-55.646, 3.5, 1.80518),
        (-26.78, 2.463, None),  # 20
        (-28.784, 1.8, 1.6968),
        (-660.853, 4.96, None),
        (-22.14, 2.1, 1.72916),
        (-112.63, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5267084A/example-1")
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
