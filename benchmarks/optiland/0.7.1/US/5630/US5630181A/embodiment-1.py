"""Zoom lens, 11 elements, 39 to 153.983 mm, f/4.46 to 10.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15, d21
    1: (2.1456, 4.3122, 2.6296, 17.4446, 7.922291),
    2: (12.6969, 2.4055, 4.5363, 9.9322, 27.57531),
    3: (24.6132, 1.8932, 5.0486, 2.3981, 64.49396),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (53.0694, 4.039, 1.48749),  # 1
        (-42.2262, 1.388, 1.86074),
        (-68.7414, d3, None),
        (-31.696, 1.01, 1.835),
        (22.2335, 0.884, None),  # 5
        (19.5737, 2.903, 1.80518),
        (-62.2141, 0.631, None),
        (-22.2485, 1.01, 1.835),
        (-195.8156, d9, None),
        (1264.136, 2.146, 1.5168),  # 10
        (-20.9008, d11, None),
        (INF, 2.272, None),
        (27.9508, 4.418, 1.5168),
        (-11.9936, 1.262, 1.84666),
        (-22.8355, d15, None),  # 15
        (-48.8629, 3.229, 1.84666),
        (-19.3572, 1.239, None),
        (-23.4, 1.262, 1.8042),
        (-78.0116, 4.236, None),
        (-14.3676, 1.515, 1.8042),  # 20
        (-72.2972, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5630181A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
