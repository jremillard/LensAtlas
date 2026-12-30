"""Zoom lens, 11 elements, 29 to 87 mm, f/3.5 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20
    1: (34.92, 4.57, 8.01, 36.7124),
    2: (11.67, 7.59, 4.99, 52.94512),
    3: (1.35, 11.24, 1.34, 73.73489),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -5.855e-06, -2.0789e-09, -2.7939e-11),
}  # fmt: skip


def rows(d8, d13, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (66.274, 1.2, 1.60311),  # 1
        (20.174, 8.86, None),
        (128.303, 1.5, 1.6779),
        (38.046, 0.7, None),
        (35.956, 3.5, 1.84666),  # 5
        (69.757, 0.2, None),
        (60.695, 2.0, 1.52538),
        (44.562, d8, None),
        (25.001, 4.46, 1.58913),
        (-55.016, 0.1, None),  # 10
        (31.21, 4.65, 1.51742),
        (-27.089, 1.0, 1.80518),
        (167.329, d13, None),
        (-81.962, 4.48, 1.80518),
        (-14.0, 1.0, 1.8061),  # 15
        (41.231, d16, None),
        (-4585.308, 3.37, 1.7725),
        (-20.293, 1.15, None),
        (-15.095, 1.0, 1.80518),
        (-24.749, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757108B2/embodiment-6")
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
