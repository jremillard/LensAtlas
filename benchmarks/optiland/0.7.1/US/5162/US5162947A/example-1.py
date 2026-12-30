"""Zoom lens, 6 elements, 28.8 to 50 mm, f/4.5 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.6, 9.52),
    2: (5.44, 21.82),
    3: (3.3, 32.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00013199124, 3.3020762e-06, -2.0227944e-08),
    4: (0.0, 6.6251988e-05, 4.351987e-06, -1.9786341e-08),
    8: (0.0, 1.9537588e-05, -2.7364726e-07, 6.8890548e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-1155.862, 2.0, 1.50137),  # 1
        (44.414, 1.83, None),
        (-20.974, 4.16, 1.49186),
        (-24.155, 3.83, None),
        (28.793, 3.18, 1.49831),  # 5
        (-8.263, 1.3, 1.80518),
        (-11.036, d7, None),
        (-19.003, 2.24, 1.58547),
        (-13.79, 5.22, None),
        (-9.774, 1.4, 1.717),  # 10
        (-62.017, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5162947A/example-1")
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
