"""Zoom lens, 12 elements, 82 to 196 mm, f/4.6 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9, d12, d17, d21
    1: (1.8446, 14.4711, 25.4004, 23.3187, 40.317169),
    2: (22.7861, 15.4045, 13.1401, 13.7042, 61.258191),
    3: (40.5469, 18.2995, 2.9565, 3.2318, 79.019556),
}


def rows(d5, d9, d12, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (94.429, 2.0, 1.80518),  # 1
        (59.382, 4.0, 1.5168),
        (INF, 0.2, None),
        (93.865, 3.4, 1.5168),
        (628.285, d5, None),  # 5
        (421.322, 1.5, 1.7481),
        (48.901, 1.0, None),
        (46.635, 2.5, 1.79504),
        (77.187, d9, None),
        (-35.631, 1.5, 1.79631),  # 10
        (233.897, 2.0, 1.80458),
        (-73.806, d12, None),
        (-635.118, 2.5, 1.62041),
        (-37.954, 0.2, None),
        (48.573, 4.5, 1.6228),  # 15
        (-30.436, 1.3, 1.79504),
        (-406.476, d17, None),
        (185.445, 2.7, 1.7847),
        (-65.898, 1.0, None),
        (-73.338, 1.5, 1.77279),  # 20
        (32.627, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5325233A/embodiment-5")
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
