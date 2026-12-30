"""Zoom copying lens, 239 to 252 mm F/5.6, magnification 0.64 to 1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (21.41, 322.341),
    2: (5.3, 455.38),
    3: (14.72, 527.592),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (60.078, 7.49, 1.691),  # 1
        (82.0, 8.15, 1.54072),
        (41.5, 4.56, None),
        (64.838, 10.62, 1.6516),
        (116.372, 12.63, None),  # 5
        (-106.775, 6.41, 1.62041),
        (-56.405, 3.64, None),
        (-40.196, 8.83, 1.60342),
        (-900.0, 11.09, 1.6779),
        (-52.2, d10, None),  # 10
        (-85.349, 8.84, 1.7495),
        (-53.858, 5.47, None),
        (-52.2, 5.0, 1.7859),
        (-112.397, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4408841A/example")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_first"] = focal_length(build(table[0:10]))
out["f_second"] = focal_length(build(table[10:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["object_3"] = None  # this program cannot calculate it
print(json.dumps(out))
