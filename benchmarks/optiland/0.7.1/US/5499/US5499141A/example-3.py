"""Zoom lens, 11 elements, 39.2 to 111.3 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d15, d21
    1: (2.0231, 1.7729, 6.8043, 14.6915, 9.530542),
    2: (8.9913, 3.6733, 4.9039, 7.7233, 24.717905),
    3: (15.4527, 6.2072, 2.37, 1.2619, 53.493078),
}


def rows(d4, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (42.3709, 1.647, 1.80518),  # 1
        (22.8367, 0.634, None),
        (22.7973, 3.928, 1.6228),
        (-238.8026, d4, None),
        (-37.2609, 1.267, 1.77279),  # 5
        (18.5908, 2.914, 1.7552),
        (-148.0219, d7, None),
        (-25.574, 1.267, 1.77279),
        (-51.6916, d9, None),
        (INF, 1.9, None),  # 10
        (81.5528, 2.027, 1.62041),
        (-44.9562, 0.127, None),
        (48.7867, 3.421, 1.5186),
        (-12.7597, 1.52, 1.80518),
        (-22.6826, d15, None),  # 15
        (-60.8357, 2.787, 1.7552),
        (-22.3536, 1.394, None),
        (-35.5209, 1.52, 1.7481),
        (-188.9484, 4.688, None),
        (-14.9094, 1.52, 1.713),  # 20
        (-136.7193, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5499141A/example-3")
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
