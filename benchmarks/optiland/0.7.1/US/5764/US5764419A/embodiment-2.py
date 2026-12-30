"""Zoom projection lens, 14 elements, 106 to 214 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 10000.0  # of the object

POSITIONS = {  # d5, d10, d12, d17, d28
    1: (3.82, 34.14, 7.54, 110.0, 21.8),
    2: (43.31, 1.96, 0.23, 110.0, 21.8),
}


def rows(d5, d10, d12, d17, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (287.387, 4.0, 1.699),  # 1
        (110.676, 12.5, 1.4875),
        (-459.845, 0.2, None),
        (89.755, 11.0, 1.5168),
        (487.576, d5, None),  # 5
        (147.927, 2.6, 1.713),
        (50.321, 30.0, None),
        (-71.063, 1.8, 1.5891),
        (49.941, 8.0, 1.6889),
        (-971.484, d10, None),  # 10
        (-128.515, 2.0, 1.4875),
        (458.497, d12, None),
        (232.338, 5.0, 1.6477),
        (-120.304, 0.2, None),
        (33.945, 7.0, 1.5407),  # 15
        (-377.44, 3.2, 1.8061),
        (36.901, d17, None),
        (2477.855, 17.0, 1.4565),
        (-122.231, 0.2, None),
        (413.36, 17.0, 1.4565),  # 20
        (-171.183, 0.3, None),
        (248.42, 15.5, 1.4565),
        (-248.42, 1.5, None),
        (-204.221, 4.0, 1.7283),
        (5491.288, 5.0, None),  # 25
        (INF, 110.0, 1.5168),
        (INF, 185.0, 1.5152),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764419A/embodiment-2")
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
