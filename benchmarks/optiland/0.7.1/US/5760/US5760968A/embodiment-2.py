"""Zoom lens, 12 elements, 85.5 to 191 mm, f/4.7 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d23
    1: (1.4053, 21.6093, 45.96686),
    2: (33.1577, 5.5585, 62.01772),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (132.8387, 4.0, 1.5168),  # 1
        (3064.5789, 0.115, None),
        (88.6525, 2.0, 1.80458),
        (50.6836, 5.0, 1.5168),
        (-399.3308, d5, None),  # 5
        (-140.8889, 1.2, 1.6968),
        (23.144, 3.5, 1.84666),
        (50.7877, 13.0, None),
        (-45.695, 1.0, 1.6516),
        (-996.6611, d10, None),  # 10
        (106.2788, 5.175, 1.50137),
        (-48.1738, 0.23, None),
        (84.4967, 6.095, 1.5186),
        (-36.835, 1.61, 1.7552),
        (-642.3547, 0.92, None),  # 15
        (32.6932, 4.14, 1.713),
        (52.107, 3.22, None),
        (INF, 22.31, None),
        (INF, 20.7, None),
        (-18.896, 2.415, 1.76684),  # 20
        (-53.3018, 0.23, None),
        (-227.2534, 3.22, 1.72825),
        (-37.5483, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760968A/embodiment-2")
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
