"""Zoom lens, 10 elements, 46.6 to 77.2 mm, f/4 to 6.7. Optiland 0.7.1.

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

POSITIONS = {  # d14, d20
    1: (13.7, 18.19),
    2: (9.24, 29.06),
    3: (2.12, 57.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 1.494e-05, 3.467e-08, 7.826e-11),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (86.139, 2.0, 1.67462),  # 1
        (18.75, 5.45, None),
        (183.47, 2.6, 1.49),
        (-189.958, 0.1, None),
        (50.422, 3.2, 1.67869),  # 5
        (100.237, 5.38, None),
        (19.345, 3.2, 1.67979),
        (25.567, 10.72, None),
        (33.918, 3.25, 1.51633),
        (-34.653, 1.4, 1.80518),  # 10
        (429.717, 1.0, None),
        (-296.889, 2.2, 1.73077),
        (-30.123, 1.2, None),
        (INF, d14, None),
        (-87.078, 3.7, 1.6),  # 15
        (-25.061, 1.22, None),
        (-42.796, 1.6, 1.78),
        (-116.511, 4.94, None),
        (-18.877, 2.0, 1.7725),
        (-79.612, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6208471B1/embodiment-2")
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
