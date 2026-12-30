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
    1: (INF, 25.44, 101.22765),
    2: (2027.062017, 25.24, 106.451651),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (87.887, 4.19, 1.62041),  # 1
        (41.957, 26.2, None),
        (-73.736, 4.97, 1.80518),
        (-125.579, 8.96, None),
        (-1075.784, 12.95, 1.6935),  # 5
        (-91.267, 3.58, None),
        (64.206, 11.12, 1.8061),
        (203.026, d8, None),
        (INF, 3.01, 1.80518),
        (57.15, 3.71, None),  # 10
        (5869.878, 8.81, 1.63854),
        (-61.501, 0.26, None),
        (51.338, 7.19, 1.713),
        (57.606, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4747676A/example-2")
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
