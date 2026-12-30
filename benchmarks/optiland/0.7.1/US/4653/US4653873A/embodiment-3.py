"""Zoom lens, 15 elements, 24.8 to 72.8 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d16, d21, d26
    1: (31.949, 3.708, 9.259, 41.583794),
    2: (12.018, 9.876, 5.946, 49.006085),
    3: (1.433, 19.311, 1.457, 59.788575),
}


def rows(d9, d16, d21, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (95.222, 1.6, 1.66672),  # 1
        (35.025, 7.6, None),
        (188.753, 4.5, 1.6968),
        (-147.207, 0.1, None),
        (105.648, 1.4, 1.62041),  # 5
        (40.548, 5.1, None),
        (-191.182, 1.3, 1.755),
        (24.566, 5.5, 1.84666),
        (66.528, d9, None),
        (86.785, 2.3, 1.713),  # 10
        (-311.359, 0.1, None),
        (78.584, 0.9, 1.84666),
        (21.564, 5.0, 1.755),
        (541.895, 0.1, None),
        (29.638, 3.7, 1.62041),  # 15
        (-436.795, d16, None),
        (-103.359, 1.9, 1.84666),
        (-28.864, 0.9, 1.713),
        (62.037, 2.3, None),
        (-31.025, 0.9, 1.713),  # 20
        (1800.352, d21, None),
        (-157.739, 3.0, 1.713),
        (-24.981, 0.1, None),
        (104.923, 7.2, 1.58913),
        (-16.23, 1.1, 1.834),  # 25
        (-57.58, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653873A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
