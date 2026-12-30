"""Zoom lens, 13 elements, 9.27 to 52.74 mm, f/1.44 to 1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d24
    1: (1.1, 25.6, 16.527, 2.0, 4.78),
    2: (14.0, 12.7, 14.287, 4.24, 4.775356),
    3: (25.7, 1.0, 16.527, 2.0, 4.77826),
}

ASPHERES = {  # surface: K
    19: (-0.670206,),
    21: (0.205496,),
}  # fmt: skip


def rows(d5, d10, d14, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (92.91, 1.1, 1.80518),  # 1
        (37.435, 5.3, 1.51633),
        (-83.892, 0.2, None),
        (29.791, 3.0, 1.60311),
        (89.158, d5, None),  # 5
        (50.0, 0.7, 1.713),
        (11.9, 3.7, None),
        (-15.467, 0.7, 1.6968),
        (17.625, 2.2, 1.84666),
        (-147.259, d10, None),  # 10
        (62.009, 3.6, 1.6968),
        (-20.512, 1.3, None),
        (-15.057, 1.5, 1.583),
        (-32.146, d14, None),
        (-83.553, 1.4, 1.583),  # 15
        (17.329, 0.5, None),
        (18.73, 5.5, 1.48749),
        (-19.298, 0.2, None),
        (19.71, 4.0, 1.492),
        (-72.807, d20, None),  # 20
        (-40.0, 2.0, 1.583),
        (-38.124, 6.89, None),
        (INF, 6.2, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5202992A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
