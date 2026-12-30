"""Zoom lens, 10 elements, 36.041 to 78.007 mm, f/3.6 to 7.7. Optiland 0.7.1.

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

POSITIONS = {  # d13, d19
    1: (10.1835, 9.954477),
    2: (4.7135, 27.8357),
    3: (1.3235, 51.82068),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (18.483, 2.95, 1.53172),  # 1
        (119.495, 1.3, None),
        (-40.0, 1.5, 1.84042),
        (33.159, 1.6, None),
        (-13.902, 2.0, 1.62588),  # 5
        (-25.047, 0.2, None),
        (111.061, 3.0, 1.7495),
        (-28.93, 0.2, None),
        (34.537, 4.0, 1.51454),
        (-10.252, 1.0, 1.86074),  # 10
        (-17.055, 2.18, None),
        (-116.105, 1.2, 1.7552),
        (-51.124, d13, None),
        (-36.708, 2.7, 1.80458),
        (-14.692, 1.66, None),  # 15
        (-12.526, 1.2, 1.834),
        (-49.501, 2.1, None),
        (-17.095, 1.3, 1.834),
        (-39.836, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-16")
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
