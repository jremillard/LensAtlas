"""Camera lens, 7 elements, 146.97 mm, f/2.9, at three distances. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (INF, 30.18, 76.37),
    2: (5866.54, 24.56, 81.99),
    3: (1037.91, 1.22, 105.33),
}


def rows(d7, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (55.096, 9.81, 1.72916),  # 1
        (344.587, 0.31, None),
        (47.0, 5.51, 1.618),
        (73.35, 4.9, None),
        (228.536, 3.0, 1.64769),  # 5
        (32.889, 9.94, None),
        (INF, d7, None),
        (100.59, 3.92, 1.804),
        (-1020.662, 1.56, None),
        (-75.545, 2.5, 1.6727),  # 10
        (140.152, 1.45, None),
        (-263.618, 2.5, 1.64769),
        (382.905, 5.94, None),
        (380.579, 6.31, 1.834),
        (-72.136, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6313955B1/embodiment-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
