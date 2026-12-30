"""Zoom lens for a photographic enlarger, 10 elements, 95 to 123 mm, f/8 to f/9.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (339.91002, 0.57917, 137.79281),
    2: (378.28035, 5.20468, 94.79699),
    3: (400.27264, 14.38414, 63.62523),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-178.3555, 2.31, 1.845033),  # 1
        (38.7485, 2.17, None),
        (40.6244, 3.01, 1.677648),
        (-1411.471, d4, None),
        (55.5926, 2.66, 1.595274),  # 5
        (-243.2109, 0.14, None),
        (28.8336, 5.46, 1.605201),
        (-50.0528, 7.98, 1.776511),
        (31.8972, 9.8, None),
        (107.52, 2.59, 1.754548),  # 10
        (30.4352, 4.9, 1.52037),
        (-47.086, 1.05, None),
        (24.8572, 4.2, 1.518723),
        (27.5167, 19.25, None),
        (-20.7264, 2.1, 1.518723),  # 15
        (-113.6105, 2.24, None),
        (2758.6812, 6.3, 1.616859),
        (-29.8412, 2.1, 1.605201),
        (-244.6821, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5696633A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
out["f_group_2"] = focal_length(build(table[4:19]))
out["f_front_part"] = focal_length(build(table[4:14]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
