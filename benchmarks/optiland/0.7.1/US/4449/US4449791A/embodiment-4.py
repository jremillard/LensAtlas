"""Copying zoom lens, 14 elements, 31.832 to 79.492 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d15, d26
    1: (746.9229, 2.515, 43.313, 53.89402),
    2: (747.4407, 14.072, 25.056, 60.56127),
    3: (748.01541, 18.818, 13.03, 67.81367),
    4: (748.9765, 17.139, 1.868, 80.624),
}


def rows(d5, d15, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (103.75, 2.4, 1.8052),  # 1
        (60.68, 11.0, 1.6703),
        (468.51, 0.1, None),
        (43.06, 4.3, 1.717),
        (57.29, d5, None),  # 5
        (42.81, 1.2, 1.4978),
        (19.56, 10.0, None),
        (576.6, 1.2, 1.4978),
        (24.6, 7.5, None),
        (-76.36, 3.5, 1.7234),  # 10
        (-39.2, 1.8, None),
        (-40.87, 1.2, 1.6223),
        (-123.32, 0.1, None),
        (20.55, 2.6, 1.7283),
        (22.48, d15, None),  # 15
        (31.18, 2.1, 1.6237),
        (-98.5, 1.0, 1.795),
        (91.8, 0.1, None),
        (20.74, 1.9, 1.6204),
        (62.37, 4.5, None),  # 20
        (-44.93, 1.1, 1.717),
        (24.86, 1.8, None),
        (-1197.33, 3.0, 1.4978),
        (-21.98, 0.1, None),
        (39.91, 2.1, 1.4978),  # 25
        (-168.56, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4449791A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:15]))
out["fg3"] = focal_length(build(table[15:26]))
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
