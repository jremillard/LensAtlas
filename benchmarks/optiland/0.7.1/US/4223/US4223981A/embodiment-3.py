"""Zoom lens, 12 elements, 80 to 196.785 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (5.313, 38.296, 11.078, 45.85595),
    2: (29.313, 23.197, 2.177, 45.856014),
    3: (43.313, 1.532, 9.87, 45.856206),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (169.3, 4.0, 1.5168),  # 1
        (-594.27, 0.12, None),
        (92.56, 1.65, 1.7557),
        (51.26, 6.85, 1.61375),
        (591.773, d5, None),  # 5
        (124.16, 1.33, 1.72),
        (39.93, 5.07, None),
        (-45.1, 1.24, 1.6),
        (41.07, 3.2, 1.76182),
        (290.359, d10, None),  # 10
        (164.56, 4.5, 1.62041),
        (-26.0, 1.25, 1.62004),
        (-116.319, d13, None),
        (43.0, 5.3, 1.56384),
        (942.715, 1.0, None),  # 15
        (-153.439, 2.0, 1.7495),
        (-587.55, 57.8, None),
        (-24.1, 2.4, 1.713),
        (-40.069, 0.2, None),
        (75.813, 4.0, 1.51823),  # 20
        (-151.0, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4223981A/embodiment-3")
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
