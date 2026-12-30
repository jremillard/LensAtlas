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
    1: (6.317, 37.867, 11.205, 45.355874),
    2: (30.317, 22.768, 2.304, 44.541232),
    3: (44.317, 1.103, 9.997, 42.751654),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (104.89, 1.65, 1.7557),  # 1
        (56.03, 6.85, 1.61375),
        (-1109.13, 0.12, None),
        (128.23, 4.0, 1.5168),
        (657.62, d5, None),  # 5
        (123.19, 1.33, 1.72),
        (39.11, 5.38, None),
        (-44.05, 1.24, 1.6),
        (41.86, 3.2, 1.76182),
        (401.44, d10, None),  # 10
        (180.0, 4.5, 1.62041),
        (-51.24, 1.25, 1.62004),
        (-109.709, d13, None),
        (43.0, 5.3, 1.56384),
        (942.715, 1.0, None),  # 15
        (-153.439, 2.0, 1.7495),
        (-587.55, 57.8, None),
        (-24.4, 2.4, 1.713),
        (-40.069, 0.2, None),
        (75.813, 4.0, 1.51823),  # 20
        (-168.69, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4223981A/embodiment-5")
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
