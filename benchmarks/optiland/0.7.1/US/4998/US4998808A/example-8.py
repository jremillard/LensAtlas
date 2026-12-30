"""Zoom lens, 9 elements, 35.999 to 78.001 mm, f/3.6 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (10.0856, 9.605753),
    2: (4.5091, 27.442481),
    3: (1.3934, 49.034081),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (16.116, 3.3, 1.54814),  # 1
        (32.991, 2.08, None),
        (-24.979, 1.7, 1.79668),
        (13.126, 0.4, None),
        (16.161, 5.5, 1.5168),  # 5
        (-30.605, 0.2, None),
        (27.335, 4.6, 1.53172),
        (-10.895, 1.7, 1.80458),
        (-15.302, 2.518, None),
        (218.227, 1.2, 1.5168),  # 10
        (-108.027, d11, None),
        (-37.337, 2.8, 1.78472),
        (-15.804, 1.8, None),
        (-14.848, 1.0, 1.80458),
        (-40.004, 2.6, None),  # 15
        (-13.934, 1.2, 1.6968),
        (-72.667, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4998808A/example-8")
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
