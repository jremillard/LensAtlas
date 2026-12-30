"""Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d19, d30
    1: (1.0, 23.785, 12.371, 40.846222),
    2: (32.501, 3.155, 1.5, 87.352094),
}


def rows(d6, d13, d19, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (212.665, 2.4, 1.80518),  # 1
        (59.801, 1.682, None),
        (79.533, 7.1, 1.58913),
        (-501.029, 0.1, None),
        (52.302, 7.7, 1.6968),  # 5
        (-2605.157, d6, None),
        (311.872, 1.5, 1.83481),
        (24.494, 7.72, None),
        (-82.168, 1.5, 1.6968),
        (22.118, 6.2, 1.84666),  # 10
        (-260.732, 1.874, None),
        (-40.014, 1.5, 1.7725),
        (1919.0, d13, None),
        (2277.644, 4.0, 1.48749),
        (-47.23, 0.1, None),  # 15
        (34.021, 7.3, 1.48749),
        (-82.361, 1.409, None),
        (-44.731, 1.5, 1.834),
        (-2339.268, d19, None),
        (24.518, 10.155, 1.51821),  # 20
        (-89.639, 0.0, None),
        (-89.639, 1.7, 1.80518),
        (-629.12, 3.701, None),
        (62.283, 1.5, 1.834),
        (18.663, 7.6, 1.54072),  # 25
        (-395.74, 0.2, None),
        (69.236, 3.918, 1.64769),
        (-6788.994, 6.941, None),
        (-16.241, 1.7, 1.7725),
        (-26.094, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4890904A/example-3")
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
print(json.dumps(out))
