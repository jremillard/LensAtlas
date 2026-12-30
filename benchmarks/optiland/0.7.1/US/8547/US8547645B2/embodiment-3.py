"""Camera lens, 9 elements, 59 mm, f/2.06. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d13, d17, d19
    1: (INF, 10.1333, 1.06, 35.0483, 1.000055),
    2: (147.3272, 15.9676, 11.0755, 57.8583, 1.000158),
    3: (93.2963, 5.4861, 24.1514, 76.6843, 1.000339),
}


def rows(d6, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (47.004, 3.68, 1.757),  # 1
        (INF, 0.1, None),
        (31.912, 3.75, 1.883),
        (42.82, 1.9, None),
        (172.793, 1.76, 1.6727),  # 5
        (25.94, d6, None),
        (INF, 4.0, None),
        (-21.741, 1.34, 1.71736),
        (130.087, 4.59, 1.6779),
        (-70.0, 5.1, 1.734),  # 10
        (-32.634, 0.1, None),
        (189.443, 3.27, 1.834),
        (-68.927, d13, None),
        (-147.495, 3.0, 1.883),
        (-47.218, 4.9, None),  # 15
        (-35.745, 1.2, 1.72825),
        (-78.467, d17, None),
        (INF, 3.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547645B2/embodiment-3")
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
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
