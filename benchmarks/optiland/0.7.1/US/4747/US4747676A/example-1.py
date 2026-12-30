"""Wide-angle lens, 7 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d14
    1: (INF, 29.05, 97.320799),
    2: (2030.288767, 28.85, 102.458623),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (75.694, 4.19, 1.62041),  # 1
        (40.957, 25.41, None),
        (-78.203, 4.97, 1.80518),
        (-174.219, 2.26, None),
        (-202.514, 12.95, 1.7725),  # 5
        (-84.758, 0.39, None),
        (63.494, 11.77, 1.8061),
        (282.74, d8, None),
        (-182.342, 5.23, 1.80518),
        (68.63, 2.54, None),  # 10
        (434.174, 6.4, 1.7725),
        (-62.338, 0.36, None),
        (49.062, 7.19, 1.71736),
        (55.98, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4747676A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
radius, thickness, index = table[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (table[1][0], 0.0, None)]))
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
